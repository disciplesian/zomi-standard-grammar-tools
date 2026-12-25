# ZRI reusable dataset and release verifier
Technical documentation: CC BY 4.0. Software: MIT.

## Install and run locally

```sh
python -m pip install .
zri-verify dataset reviewed.jsonl --kind parallel
zri-verify dataset reviewed.jsonl --kind parallel --provider
zri-verify manifest release-manifest.json --root ./release-package
```

Both commands return JSON counts and exit 1 on detected errors. Reports contain no row text, identifiers, source paths or speaker identifiers. Use only authorized material. No network calls, training, export, or data modification occurs.

## JSONL record contract

One UTF-8 JSON object per line. Required nonempty string fields:
`id`, `source_group`, `source_ref`, `license`, `review_status`, `rights_status`, `split`.
IDs should be stable opaque strings. Source group should identify shared underlying work or collection, not private names. Include exact source locators within authorized research storage. Split: train, validation, test. The release screen requires declared approved review and cleared rights. These declarations are not verified by software.

| Kind | Additional required fields |
| --- | --- |
| parallel | source_text, target_text |
| lexicon | headword, definition |
| text | text |
| speech | transcript, speaker_group, audio_path |
| annotation | text, label |

The verifier detects duplicate IDs, source-group leakage, normalized input overlap across splits, repeated normalized inputs for parallel/text/annotation, unapproved review, uncleared rights, unsupported license labels, malformed JSON, duplicate JSON keys, unexpected control characters and non-NFC records (reported as a diagnostic). Speech additionally checks pseudonymous speaker-group separation and safe relative audio paths. Lexicon polysemy and repeated speech utterances within one split are permitted. It does not verify audio bytes, audio metadata, private consent receipts, PII, semantic similarity, linguistic correctness, quality scores, source-level rights, or sample representativeness. Normalization is diagnostic and not a spelling correction.

Use `--provider` for a deliberately conservative CC0/CC BY 4.0 screen; other licenses may be suitable with a documented provider-specific review. Do not convert a license merely to pass this check.

## Manifest contract

Adapt the existing template; set template_only to false only for a real release. Each entry in files must contain relative POSIX path, lowercase SHA-256 digest, and byte size. Include publication approval, exact version, license, language display name Zomi, language code ctd, artifact type and publisher. Verify all listed files are regular files under the chosen root, not symlinks. The verifier checks size and digest and rejects traversal, duplicates and incomplete approval metadata. It does **not** ensure there are no extra unlisted files; package only the explicitly approved inventory in a clean staging directory. It does not authenticate the approving person or certify rights.

## Project integration

- Grammar: keep the specialized ZSG CSV validator; use this tool for separately prepared JSONL annotation/parallel datasets.
- Corpus and Library: use text records for separately authorized excerpts; not bulk archive publication.
- Dictionary: use lexicon records, allow multiple senses; preserve original source and sense identifiers.
- Translation: audit parallel records; hold out entire source groups.
- Speech: additionally validate audio files and consent; reserve entire speakers in one split.
- AI chat and NLP: audit annotation or text records; use a disjoint independent benchmark.
- Scripture and cultural media: never assume that a software license clears the content; require rights-holder and cultural review.

Keep source material, permission evidence and private archives out of public repositories. Publish clean code, synthetic examples and separately authorized artifacts. Use the project-specific ZRI standard for manual acceptance and publication gates.

## Distribution hold
Public dataset/model manifests require `distribution_class: public_reviewed_nonrestricted`. The checker rejects declared restricted-dictionary markers and known master/derivative hashes. This is a conservative guard, not a proof against transformed or undeclared content. Keep raw and private derivatives off publication runners.

## Confidentiality screen
The release manifest verifier checks inventoried files for common credential patterns and sensitive filenames, without printing matching values. It does not prove that secrets are absent, decrypt archives, or replace a dedicated secret scanner and human review. Keep confidential source inventories and keys private; never put secrets in CI logs or artifacts.
