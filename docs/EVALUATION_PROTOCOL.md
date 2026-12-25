# Evaluation, reproducibility and quality protocol

Version 1.0 | Zomi Research Institute | CC BY 4.0.

Every project should report evidence rather than manufactured readiness scores.
Define the task, population/domain, evaluation unit, dataset version, authorized
uses, baseline, metric, independent reviewer and success threshold before testing.

## Review design

1. Freeze source groups and record hashes before selecting train/development/test.
2. Remove exact duplicates across splits, then assess near duplicates, shared
   editions, translated versions, reprints and related speaker/session IDs.
3. Hold out complete source families; for speech, hold out speakers. Avoid model
   tuning on the final test set or sharing test reference answers to providers.
4. Recruit appropriate native-speaker/domain reviewers; anonymize where possible,
   maintain independent annotation and adjudicate disagreements.
5. Report label/category counts, domains, varieties and limitations. Document
   excluded samples and why. Do not force one answer where variants are valid.
6. Evaluate real approved held-out examples separately from synthetic smoke tests.
7. Compare reproducible baselines with the same approved evaluation set and
   predeclared scoring choices. Publish failed cases alongside aggregate results.

## Metrics and interpretation

- Classification/grammar: accuracy, macro F1, per-label precision/recall,
  inter-reviewer agreement, coverage and abstention.
- Speech/OCR: WER = (substitutions + deletions + insertions) / reference words;
  CER uses reference characters. Declare normalization and segmentation rules.
  Scores can exceed 100% when insertion errors are large.
- Translation: chrF or other documented automated measures plus independent
  ratings on meaning, naturalness, named entities, terminology and omissions.
- Retrieval/QA: evidence retrieval, citation correctness, faithful answers,
  abstention and harmful-error rates.
- Accessibility: keyboard, zoom, contrast, responsiveness and reduced-motion
  test evidence, not an unsupported compliance badge.

For each report record version/revision, source scope, evaluation count,
uncertainty where applicable, scoring code, runtime, dependency versions,
limitations, date and authorized evaluator. A missing metric must be shown as
not measured, never inferred from a structural check.

## Publication threshold

No universal metric threshold is asserted. Publish even unsuccessful research
results as a clearly labeled experiment only if source permissions allow it.
Claims of production readiness need task-specific acceptance thresholds,
security review, independently measured performance and an appropriate use-case
owner decision. Keep test answers and private review receipts outside training
and public releases where required.
