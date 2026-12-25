"""Offline ZRI dataset and release checks. MIT; no network or source text in reports."""
import argparse
import collections
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path, PurePosixPath
from .secret_screen import contains_sensitive_material

KINDS = {
    "parallel": ("source_text", "target_text"),
    "lexicon": ("headword", "definition"),
    "text": ("text",),
    "speech": ("transcript",),
    "annotation": ("text", "label"),
}
SPLITS = {"train", "validation", "test"}
LICENSES = {"MIT", "Apache-2.0", "CC0-1.0", "CC-BY-4.0", "CC-BY-SA-4.0", "CC-BY-NC-4.0", "CC-BY-NC-SA-4.0"}
MAX_LINE = 2_000_000
RESTRICTED_DICTIONARY_HASHES = {"c5feab441b6009426b68bf93c1af48fc2339b3e8d77ba9ada10cdd965fe258cf", "633247dcee4a0b086ccdfcd91d14c8a36798fb24fbdb2db23616e05dcafb178e"}
RESTRICTED_SOURCE_MARKERS = ("zomi-dictionary-research-dataset", "zri-dict-", "restricted_dictionary", "dictionary_master")

def normalized(value):
    return " ".join(unicodedata.normalize("NFC", value).casefold().split())

def valid_text(value):
    return isinstance(value, str) and bool(value.strip()) and not any(
        unicodedata.category(c) in {"Cc", "Cs"} and c not in "\n\r\t" for c in value)

def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result

def parse(line):
    return json.loads(line, object_pairs_hook=unique_object, parse_constant=lambda x: (_ for _ in ()).throw(ValueError("nonfinite number")))

def report(errors, **metrics):
    return {"passed": not errors, "errors": dict(sorted(errors.items())), **metrics,
            "scope": "Technical checks only; no linguistic, consent or rights certification."}

def audit_dataset(path, kind, provider=False):
    errors = collections.Counter()
    splits = collections.Counter()
    groups, speakers, ids, examples = {}, {}, set(), {}
    count = non_nfc = 0
    fields = KINDS[kind]
    with Path(path).open("rb") as stream:
        while True:
            raw = stream.readline(MAX_LINE + 1)
            if not raw:
                break
            count += 1
            if len(raw) > MAX_LINE:
                errors["oversized_line"] += 1
                while raw and not raw.endswith(b"\n"):
                    raw = stream.readline(MAX_LINE + 1)
                continue
            try:
                row = parse(raw.decode("utf-8"))
            except (UnicodeError, ValueError, RecursionError):
                errors["invalid_json_or_utf8"] += 1
                continue
            if not isinstance(row, dict):
                errors["record_not_object"] += 1
                continue
            required = ("id", "source_group", "source_ref", "license", "review_status", "rights_status", "split", *fields)
            if kind == "speech":
                required += ("speaker_group", "audio_path")
            if any(not valid_text(row.get(k)) for k in required):
                errors["missing_or_invalid_fields"] += 1
                continue
            ident, group, split = (row[k] for k in ("id", "source_group", "split"))
            if ident in ids:
                errors["duplicate_id"] += 1
            ids.add(ident)
            if split not in SPLITS:
                errors["invalid_split"] += 1
                continue
            splits[split] += 1
            if groups.setdefault(group, split) != split:
                errors["source_group_overlap"] += 1
            if row["review_status"] != "approved":
                errors["review_not_approved"] += 1
            if row["rights_status"] != "cleared":
                errors["rights_not_cleared"] += 1
            if row["license"] not in LICENSES:
                errors["unsupported_license"] += 1
            if provider and row["license"] not in {"CC0-1.0", "CC-BY-4.0"}:
                errors["provider_license_requires_review"] += 1
            if kind == "speech":
                if speakers.setdefault(row["speaker_group"], split) != split:
                    errors["speaker_overlap"] += 1
                if not safe_relative(row["audio_path"]):
                    errors["unsafe_audio_path"] += 1
            if any(unicodedata.normalize("NFC", row[f]) != row[f] for f in fields):
                non_nfc += 1
            # Parallel and annotation inputs must not leak into another split, even if targets differ.
            key = hashlib.sha256(normalized(row[fields[0]]).encode()).hexdigest()
            if key in examples:
                if examples[key] != split:
                    errors["normalized_input_overlap"] += 1
                elif kind != "lexicon" and kind != "speech":
                    errors["duplicate_normalized_input"] += 1
            else:
                examples[key] = split
    if not count:
        errors["empty_dataset"] += 1
    return report(errors, records=count, split_counts=dict(sorted(splits.items())),
                  source_groups=len(groups), non_nfc_records=non_nfc, kind=kind)

def safe_relative(value):
    if not isinstance(value, str) or not value or "\\" in value or ":" in value or "\x00" in value:
        return False
    p = PurePosixPath(value)
    return not p.is_absolute() and all(x not in {"", ".", ".."} for x in value.split("/"))

def digest(path):
    h = hashlib.sha256()
    size = 0
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
            size += len(chunk)
    return h.hexdigest(), size

def audit_manifest(path, root):
    issues = collections.Counter()
    root = Path(root).resolve(strict=True)
    manifest = parse(Path(path).read_text(encoding="utf-8"))
    if not isinstance(manifest, dict):
        return report({"manifest_not_object": 1}, files_checked=0)
    if manifest.get("template_only") is not False:
        issues["template_not_release"] += 1
    if manifest.get("publisher") != "Zomi Research Institute" or manifest.get("display_language") != "Zomi" or manifest.get("language_code") != "ctd":
        issues["invalid_identity_metadata"] += 1
    if manifest.get("artifact_type") not in {"dataset", "model", "software", "documentation"}:
        issues["invalid_artifact_type"] += 1
    if not valid_text(manifest.get("version")) or manifest.get("license") not in LICENSES:
        issues["missing_version_or_license"] += 1
    if manifest.get("publication_approved") is not True:
        issues["publication_not_approved"] += 1
    if manifest.get("artifact_type") in {"dataset", "model"} and manifest.get("distribution_class") != "public_reviewed_nonrestricted":
        issues["distribution_class_not_public_reviewed"] += 1
    # Conservative local release guard: declared source markers, known pinned hashes.
    # This is not a proof that an arbitrary transformed file is free of restricted data.
    declared = json.dumps(manifest, ensure_ascii=False).casefold()
    if any(marker in declared for marker in RESTRICTED_SOURCE_MARKERS) or any(h in declared for h in RESTRICTED_DICTIONARY_HASHES):
        issues["restricted_dictionary_distribution_hold"] += 1
    files = manifest.get("files")
    checked = 0
    seen = set()
    if not isinstance(files, list) or not files:
        return report({**issues, "missing_file_inventory": 1}, files_checked=0)
    for item in files:
        if not isinstance(item, dict) or not safe_relative(item.get("path")):
            issues["unsafe_file_path"] += 1
            continue
        rel = item["path"]
        if rel in seen:
            issues["duplicate_file_path"] += 1
            continue
        seen.add(rel)
        p = root / rel
        try:
            if any((root / PurePosixPath(*PurePosixPath(rel).parts[:i])).is_symlink() for i in range(1, len(PurePosixPath(rel).parts)+1)):
                raise ValueError("symlink")
            if not p.resolve(strict=True).is_relative_to(root) or not p.is_file():
                raise ValueError("not a regular package file")
            actual_hash, actual_size = digest(p)
            if contains_sensitive_material(p):
                issues["possible_secret_material"] += 1
        except (OSError, ValueError, RuntimeError):
            issues["unreadable_or_unsafe_file"] += 1
            continue
        checked += 1
        if not isinstance(item.get("sha256"), str) or not re.fullmatch("[0-9a-f]{64}", item["sha256"]) or actual_hash != item["sha256"]:
            issues["checksum_mismatch"] += 1
        if type(item.get("bytes")) is not int or actual_size != item["bytes"]:
            issues["size_mismatch"] += 1
    return report(issues, files_checked=checked)

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    data = sub.add_parser("dataset", help="Audit UTF-8 JSONL")
    data.add_argument("path", type=Path)
    data.add_argument("--kind", choices=KINDS, required=True)
    data.add_argument("--provider", action="store_true", help="Conservative license screen; not a legal determination")
    m = sub.add_parser("manifest", help="Verify listed package files")
    m.add_argument("path", type=Path)
    m.add_argument("--root", type=Path, required=True)
    args = p.parse_args(argv)
    try:
        result = audit_dataset(args.path, args.kind, args.provider) if args.command == "dataset" else audit_manifest(args.path, args.root)
    except (OSError, ValueError, RecursionError):
        result = report({"unreadable_or_invalid_input": 1})
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["passed"] else 1

if __name__ == "__main__":
    sys.exit(main())

