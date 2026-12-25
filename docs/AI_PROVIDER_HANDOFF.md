# AI provider and academic handoff protocol

Version 1.0 | Zomi Research Institute | original technical guide: CC BY 4.0.

This is a vendor-neutral interoperability and due-diligence guide, not a claim
that Google, Meta or any other party has accepted or integrated ZRI data.

## Choose the intended task

| Task | Recommended eligible artifact | Required evaluation |
| --- | --- | --- |
| Language identification | Labeled, domain-diverse UTF-8 texts | Per-class precision, recall, macro F1 |
| Machine translation | Reviewed source-target pairs with direction and context | Held-out source-group metrics and native-speaker meaning/terminology review |
| Speech recognition | Consented audio, verified transcript, speaker ID | Speaker-disjoint WER/CER, condition breakdown |
| TTS | Explicit synthesis permission, audio/transcript alignment | Speaker consent, intelligibility and naturalness, misuse controls |
| Grammar/POS | Reviewed annotation with span IDs, label, rationale | Held-out accuracy/F1, ambiguity and abstention |
| OCR | Authorized page images and verified transcription | CER/WER, layout accuracy |
| Retrieval and QA | Rights-cleared passages, exact locators and references | Faithfulness, citation accuracy, abstention |

## Submission bundle

1. Public artifact URL and immutable revision (or authorized private handoff).
2. Data card/model card, exact license, attribution, scope and restrictions.
3. Manifest of file paths, SHA-256 hashes, sizes, formats, record counts and splits.
4. Schema specifying display name Zomi, machine code ctd, persistent IDs,
   raw versus normalized values, source identifiers and version.
5. Source-level rights summary covering contemplated provider use; retain actual
   private evidence securely. Commercial provider use is not automatically
   authorized under a noncommercial license.
6. Human review process and independent evaluation report. Report actual counts,
   method, versions, baseline, limitations and material errors.
7. Document loader instructions and synthetic test fixture. Include format examples
   without exposing real restricted source contents or credentials.
8. Institutional contact/correction route and maintainers. Never imply provider
   endorsement or partnership without documented confirmation.

## Format recommendations

Text/parallel datasets: UTF-8 JSONL or Parquet, CSV for human inspection;
use NFC-derived lookup strings while preserving original text. For speech:
WAV/FLAC with documented rate, reference transcript, speaker-disjoint split,
consent scope and file hashes. For literature: Markdown or accessible HTML,
page/edition references, rights and bibliographic metadata. Retain raw originals
only in authorized storage.

## Provider coordination

- Meta research: consult the actual Omnilingual ASR repository and its current
  documentation before proposing ASR material.
- Google: check current Cloud Translation language and product documentation,
  then verify the appropriate provider submission route; a public dataset is not
  a language-support request or acceptance.
- Hugging Face: release approved datasets and models separately, with YAML
  metadata and accurate cards. Do not upload restricted archives.
- University and NGO teams: use the same manifest/card contract and documented
  access approval; never bypass consent or source-specific rights.

Links: https://github.com/facebookresearch/omnilingual-asr,
https://docs.cloud.google.com/translate/docs/languages,
https://huggingface.co/docs/hub/datasets-cards,
https://huggingface.co/docs/hub/model-cards.

## Validation and reuse

The public zsg-tools software provides CSV structure checks for the ZSG record
schema. Its validity flag is not a rights, consent or AI-provider acceptance
certificate. Use task-specific checks and the central release gate in addition.
