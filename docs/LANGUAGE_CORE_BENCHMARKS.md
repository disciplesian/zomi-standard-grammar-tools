# ZRI shared language core and benchmark programs
Technical guide (CC BY 4.0); software MIT.

## Data and model
- Historical dictionary derivative: 24,944 lexical rows; both repository mirrors are now private and further distribution is on hold. Existing valid CC BY 4.0 rights remain unaffected.
- [Experimental source POS label research model](https://huggingface.co/ZomiLanguage/zri-source-pos-research-baseline): JSON character n-gram naive Bayes model; not contextual POS, grammar correction, MT or an LLM.

## Reference service
Install from this repository: `python -m pip install .`. Use a local, separately authorized private dictionary CSV or synthetic fixture; do not fetch bulk data for public use. Build an index: `zri-core build-index dictionary.csv dictionary.sqlite`. Inspect tokens: `zri-core inspect "text"`. Exact lookup: `zri-core lookup dictionary.sqlite "query" --language en`. Run the local reference server: `python -m zsg_tools.service --db dictionary.sqlite`. It binds exclusively to 127.0.0.1:8765; use it only as a local research reference. Production requires an authenticated HTTPS proxy, request limits, access controls, monitoring, cache governance, load testing and independent security review. Do not expose an unprotected server or forward private records to third parties. Browser/mobile apps must use their authorized backend, not loopback on a remote device.

API: GET /v1/health; POST /v1/lookup {query, language: en|ctd, limit: 1–100}; POST /v1/inspect {text}. JSON body max 64 KiB. Returns preserved source labels or Unicode code-point token offsets. It doesn't provide fuzzy search, morphological rules, contextual correction, translation, speech, TTS or OCR. Exact lookup uses bound SQL parameters and no data modifications.

## Benchmark programs (implemented scoring harness; data collection pending)
| Track | Metric / acceptance |
| --- | --- |
| ZomiBench | normalized exact match, including explicitly reviewed reference answers |
| ZomiMT-Bench | mean sentence character F-score (chrF beta=2, effective orders 1–6; not chrF++) |
| ZomiSpeech-Bench | corpus word error rate; separate speaker groups |
| ZomiGrammar-Bench | normalized exact match on independently reviewed cases |
| ZomiOCR-Bench | corpus character error rate (Unicode NFC; spaces included) |
| ZomiCulture-Bench | approved human rubric: factual accuracy, cultural respect, source grounding, language quality, each 0–4 |

Each reference JSONL row must include id, input, reference, source_group, review_status=approved, rights_status=cleared, split=test. Speech also requires speaker_group. Prediction JSONL has id and prediction; culture uses reviewer, review_status=approved and four integer rubric scores. The development inventory JSONL must include all training/validation source groups and SHA-256 of NFC/casefold/whitespace-normalized inputs; for speech include speaker_group. An empty inventory is only defensible for a model with no disclosed development data, and does not establish independence. The tool rejects duplicate IDs, unmatched predictions and exact declared overlap. It cannot detect all semantic near duplicates or verify permissions, unseen pre-training, speaker identity or reviewer authority. Use independently reviewed references and publish aggregate results with model revision, methodology, uncertainty, and actual counts. Synthetic tests exercise mechanics only.

```sh
zri-bench --track ZomiMT-Bench --cases reference.jsonl --predictions outputs.jsonl --development-inventory development.jsonl
zri-source-pos dictionary.csv research-model
```

Provider handoff: share technical documentation and public-safe metadata only; no bulk dictionary or new dictionary-derived model handoff without explicit authorization. For actual MT request independently reviewed parallel sentences from multiple genres; for corpus and Bible work require edition-specific permissions. For ASR use consented audio and speaker-disjoint WER; for TTS require explicit voice-synthesis consent. No approval for a provider's training, integration, or product inclusion is claimed.
