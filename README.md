# Zomi Standard Grammar — Research Tools

**Zomi Research Institute** | v0.1.0-rc.1 | Code-only research preview

Zomi Standard Grammar (ZSG) supports reusable linguistic research, editorial
workflows and language technology for the Zomi language. Zomi is the display
language; the machine-readable language identifier is `ctd`.

This source distribution provides an offline Python CSV validator, JSON Schema,
and JSONL export utility. It does not contain a grammar dataset, private review
archive, dictionary, Bible text, model weights, or live API. It does not correct
grammar or measure linguistic accuracy.

## Try the browser preview

The [Hugging Face Space](https://huggingface.co/spaces/ZomiLanguage/zomi-standard-grammar-tools) offers a responsive research toolkit with local CSV structure checking, JSONL preview conversion, Unicode NFC inspection, citation generation and research guides. The synthetic sample is not linguistic data. Use the Python tool for the additional checks. The interface is also available as [`docs/index.html`](docs/index.html).

## Install and use

Python 3.10 or newer. From the extracted source directory:

```sh
python -m pip install .
zsg-tools /path/to/reviewed.csv --expected 300
zsg-tools /path/to/reviewed.csv --expected 300 --export /path/to/new.jsonl
```

Without installation: set PYTHONPATH=src and run `python -m zsg_tools`.
The output is a JSON structural validation report. The exporter refuses to
overwrite an existing path; keep inputs and outputs in your authorized workspace.
It checks declared review and rights fields, not authenticity of approvals.
A successful report does not grant permission to publish or train.

## Cross-project dataset and release verifier

The new `zri-verify` CLI provides local JSONL quality screens for parallel translation, lexicon, text, speech and annotation records and checks release manifest file hashes and sizes. See the [reusable verifier guide](docs/DATASET_RELEASE_VERIFIER.md) for schemas, commands and limitations.

```sh
zri-verify dataset reviewed.jsonl --kind parallel
zri-verify manifest release-manifest.json --root ./release-package
```

## Schema

The CSV uses UTF-8 and these exact headers (order may vary):

```csv
id,category,prompt,answer,review_status,reviewer,review_date,source_ref,source_group,rights_status,split,authorship
```

IDs must preserve leading zeroes. The expected count defines the contiguous
ID sequence beginning at 001. Source-group values keep related entries
together in one split. The machine-readable schema is bundled in
`src/zsg_tools/record.schema.json`. The structural validator also checks
duplicate normalized prompts, category and metadata values, and invalid controls.

## Testing

```sh
PYTHONPATH=src python -m unittest discover -s tests -v
```

Run the browser-utility tests with `node --test tests/browser-tools.test.cjs` (Node.js 20 or newer).

Test fixtures are deliberately synthetic. They do not establish linguistic or
rights review or represent real research corpus records.

## Governance and rights

Zomi Research Institute is the institutional home of this project. The MIT
license covers the software in this code-only distribution, not independently
sourced literature, datasets, recordings or models. Cite the Institute and
credited contributors. Data releases require separately verified source-specific
permissions, attribution, human review, and publication approval.

Website: https://zomiresearch.com
Language resource center: https://zomilanguage.com
Hugging Face organization: https://huggingface.co/ZomiLanguage

Original policy and cultural/community guidance documents are licensed CC BY-NC 4.0 as marked; the technical handoff/evaluation documentation and reusable templates use CC BY 4.0 as marked. The MIT code license does not supersede those content licenses.

See CITATION.cff, CONTRIBUTING.md, SECURITY.md, CHANGELOG.md.

## Public-benefit research and release resources

- [White paper — A Living Language, A Shared Future](https://github.com/disciplesian/zomi-standard-grammar-tools/blob/main/docs/WHITEPAPER.md) (public consultation version 1.0).
- [Data governance](https://github.com/disciplesian/zomi-standard-grammar-tools/blob/main/docs/DATA_GOVERNANCE.md), [community charter](https://github.com/disciplesian/zomi-standard-grammar-tools/blob/main/docs/COMMUNITY_CHARTER.md), [evaluation protocol](https://github.com/disciplesian/zomi-standard-grammar-tools/blob/main/docs/EVALUATION_PROTOCOL.md), [AI provider handoff guide](https://github.com/disciplesian/zomi-standard-grammar-tools/blob/main/docs/AI_PROVIDER_HANDOFF.md).
- [Dataset card, model card and release manifest templates](https://github.com/disciplesian/zomi-standard-grammar-tools/tree/main/templates).
- [Interactive public research toolkit](https://huggingface.co/spaces/ZomiLanguage/zomi-standard-grammar-tools): local CSV/JSONL preview, Unicode NFC inspection and citation generation.

The public toolkit is a code-only preview. A project adopting the standard is not thereby certified, nor has its underlying data been licensed or approved for training. Follow its release gates and verify permissions per artifact.

## Shared language infrastructure and benchmark harness

The public code-only package now includes `zri-core` (local Unicode text inspection, source-preserving SQLite dictionary search), `zri-bench` (six research benchmark tracks with exact match, chrF, WER, CER and independently assigned cultural review scores), and `zri-source-pos` (exploratory source-label classifier). See [ZRI language core and benchmark guide](docs/LANGUAGE_CORE_BENCHMARKS.md). The separately licensed historical dictionary research dataset is now private and further distribution is on hold; existing valid CC BY 4.0 rights are unaffected. Use only authorized local data or synthetic fixtures. These tools do not provide production translation, grammar correction, ASR, OCR, TTS or independent linguistic certification.
