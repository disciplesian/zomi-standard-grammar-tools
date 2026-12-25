# A Living Language, A Shared Future
## Zomi Language and Literature: A Public-Benefit Research and AI Infrastructure White Paper

**Zomi Research Institute (ZRI)** | Institutional white paper | Version 1.0 | December 25, 2026

Prepared for public consultation by Zomi Research Institute. This is an institutional technical and policy proposal, not a peer-reviewed paper, a certification of linguistic accuracy, or a claim of endorsement by an AI provider. Cite the version and specific artifact used.

## Executive summary

Zomi is a living language, a means of transmitting culture, tradition, faith, literature, community history and everyday knowledge. The aim of the Zomi Research Institute is to preserve these resources with dignity and to make responsibly authorized language technology useful to Zomi and non-Zomi people alike. A sustainable digital ecosystem should enable people to read, write, learn, translate, search, speak, contribute and build with Zomi rather than treating the language only as a collection of training examples.

ZRI proposes an interoperable, community-centered infrastructure uniting grammar, dictionaries, corpora, literature, translation, speech, handwriting and optical character recognition, educational resources, and research tools. Its public software should be accessible, documented, reproducible and independently reusable. Its data and models should be released only at the appropriate level of authority, consent, review and provenance. Public benefit is the purpose; unconditional access to every community record is not.

The first verifiable milestone is a code-only research preview of Zomi Standard Grammar Tools (v0.1.0-rc.1) on GitHub, with a public Hugging Face browser demonstration. The tools validate structured records and support JSONL export. They do not yet constitute a public verified grammar corpus, production correction system or independently evaluated model. The Institute's other research programs are at varying stages of maturity; this white paper defines the common target and acceptance standards, not a claim that all targets have been achieved.

## 1. Vision, mission and public benefit

Vision: a future in which Zomi literature and language knowledge are preserved by the people, available to future generations, and supported by modern digital technology without surrendering cultural agency.

Mission: support systematic research, responsible digitization, high-quality open tools, community education, and evidence-led development of Zomi language AI. Build bridges among speakers, learners, linguists, educators, translators, developers, libraries, archives, academic institutions, public agencies, NGOs and technology providers.

The Institute should prioritize useful, accessible resources over competition for its own sake. Distinction should arise from trustworthy evidence, cultural integrity, sound software, excellent documentation, transparent limitations, and reliable public access. No comparative superiority is claimed without a defined independent benchmark.

## 2. Cultural and linguistic integrity

Zomi is the public display name used throughout the ecosystem. Machine-readable language identifier ctd may be used where a compatible ISO language code is required. Preserve regional, historical and individual usage in metadata rather than replacing it with assumed standards. An editorial recommendation should be distinguishable from attested descriptive evidence.

Retain original text alongside normalized, corrected, translated or annotated derivatives. Record edition, author or contributor, exact source locator, transformation method, and record revision. Do not silently standardize disputed spellings, replace distinct translations with single assumed equivalents, or flatten cultural terms into misleading English glosses. Record alternative forms, register and context; permit community correction.

Ethical preservation means that families, authors, narrators and cultural custodians can participate in decisions about materials that concern them. Sensitive oral histories, ceremonial or restricted materials, minors' information and private correspondence are not automatic AI training resources. Where community norms require restricted access, respect those norms and document permissible use privately. Do not assume that the Institute's stewardship conveys ownership of all Zomi cultural material.

## 3. Research infrastructure and public services

The architecture separates five layers. Source stewardship manages original files, consent, edition identification and permission evidence. Editorial processing extracts text, normalizes copies, records annotations and resolves disagreements. Release engineering freezes eligible material, validates schemas, assigns licenses and checksums, and publishes clean versions. Model development uses independently reviewed evaluation sets and documented methods. Public services expose approved reusable outputs through accessible websites, applications, packages and APIs.

Core programs are Zomi Standard Grammar, Dictionary, Corpus, Literature and Digital Library, Speech, NLP, Translator, Language Learning, and Zomi Chat. A common project registry coordinates version links, maintainers, canonical IDs, source attribution, release status and correction history. Each project remains independently maintained and reusable; shared infrastructure does not imply a single monolithic service.

The public should be able to find stable resource descriptions, download approved machine-readable files, follow example code, report issues, cite exact editions and use basic tools without submitting private information. Accessible mobile interfaces and downloadable documents support communities whose networks or devices are limited. Government, clinical, legal and education settings require domain-specific validation and qualified human oversight; experimental AI must not replace a professional interpreter or authoritative source in consequential decisions.

## 4. Data lifecycle and legitimate release boundaries

Ingestion creates a stable source identity and cryptographic fingerprint. A rights steward records the rights holder, permission evidence, source scope, applicable license, attribution and explicit allowed uses. Distinguish storage, research, evaluation, training, redistribution, commercial redistribution and model distribution. Do not infer permission from access, possession or previous review. Record a lawful basis and consent, where required, for speech or personal information, and keep private receipts outside public packages.

Preparation preserves original text and media separately. Create versioned derivatives; identify extraction errors, duplicates, PII risks, cultural sensitivity and related documents. Split by source or speaker groups before fitting models; test leakage across editions, paraphrases and near-duplicates. A corpus of documents is not by itself a verified set of sentences or annotated language examples.

Editorial review identifies reviewers, dates, decisions, exact record versions and rationale. For contested or high-impact content, require independent reviewers and an adjudicator. AI-assisted suggestions are labeled as such and are never treated as native-speaker approval. Release engineering uses a strict allowlist, exact hashes, approved licenses, independent technical and linguistic review, a private rights register and owner publication approval. Publish fresh release history rather than exposing the private research archive. A validator verifies declared structure and integrity, not legal clearance or authentic human judgment.

The public package must include a dataset or model card, citation details, data dictionary, changelog, split statistics, known limitations, reproducible loading instructions and stable version identity. Document withdrawal and correction procedures. Public releases of licensed content may remain in third-party copies even after a maintainer withdraws a link, so communicate this limitation before consent is obtained.

## 5. Interoperability and AI-provider cooperation

A reusable resource should describe what it contains, what a recipient may do with it, and how to verify it. Recommended formats: UTF-8 CSV and JSONL for exchange; Parquet for scalable authorized datasets; JSON Schema for validation; WAV or FLAC with documented sample rate and verified transcripts for speech; WebVTT for timed text; UTF-8 Markdown or structured HTML for accessible literature; stable bibliographic records using CFF and BibTeX or RIS; DCAT-compatible metadata for resource catalogs.

Each release carries stable record IDs, language code and display name, source identifiers, license identifiers, version, checksums, review status, original and normalized values where relevant, and a machine-readable data contract. Use Unicode NFC for derived lookup values without altering the primary source. For parallel data, retain aligned source/target IDs, direction, domain, source groups and independently reviewed alignment evidence.

AI providers such as Meta, Google and other research teams can benefit from transparent, consistently structured resources. A provider handoff should identify the intended task, eligible license scope, distribution conditions, domains, orthographic variation, split isolation, evaluation metrics and known limitations. Supply a clean receipt and reproducible loader, not a private archive or credentials. For translation, separate parallel training material from independently reviewed evaluation and report direction-specific error patterns, including omissions and cultural meaning. For ASR, use consented audio, speaker-disjoint evaluation, reference transcripts and both word and character error rates. Check each provider's current acceptance process and license compatibility before submission; no provider integration, acceptance, partnership or ingestion is asserted by this paper.

A neutral vendor pathway includes a stable public repository, artifact card, data rights summary, task-specific benchmark protocol and contact route. Providers should evaluate representative Zomi domains, age-appropriate material, speakers and varieties before making access or quality claims. Publicly reusable software may permit commercial use; datasets designated noncommercial cannot be treated as unrestricted commercial training data. Seek separate authorization if a commercial use is not covered.

## 6. Safety, privacy and responsible AI

Use an explicit risk register informed by NIST's AI Risk Management Framework. Governance defines responsible roles and approval authority. Mapping identifies affected people, intended use and reasonably foreseeable misuse. Measurement evaluates accuracy, bias, uncertainty and security. Management defines mitigation, escalation, incident response, correction and decommissioning.

Minimize personal data; avoid collecting unnecessary identity attributes; segregate consent evidence and authentication secrets; use least privilege and secure storage; keep protected data out of public repository history. Review raw files, document metadata, logs and derived artifacts before release. Do not upload restricted material to external AI services without authorization. Do not release datasets containing private voice recordings or identifiable information merely because a technical check passes.

Models and tools must disclose their limits, avoid fabricated citations, preserve variation, support abstention and corrections, and distinguish machine-generated output from reviewed evidence. Establish a private security or incident reporting channel and an accessible public correction route. Triage, contain, preserve necessary evidence privately, revoke exposed credentials if applicable, notify relevant parties according to the applicable policy, and document corrective action. Do not claim legal compliance or security certification without an appropriate assessment.

Adopt WCAG 2.2 AA as an accessibility target for public interfaces, with keyboard access, visible focus, sufficient contrast, reduced-motion preferences, mobile layouts and text alternatives. Conformance requires testing; design targets are not certification.

## 7. Quality evaluation and reproducibility

Evaluate each project at the appropriate level. Grammar tools: structural validity, precision and recall on independently annotated linguistic tasks, inter-reviewer agreement, valid-variant acceptance and abstention. Dictionary: entry integrity, sense distinction, referential completeness and source traceability. Corpus: extraction coverage, alignment, duplicate/leakage auditing and errors by source type. Translation: direction-specific chrF or other documented automated metrics, human meaning preservation, terminology and cultural-context review. Speech: WER and CER, breakdown by domain and recording conditions, speaker isolation and consent coverage. OCR: CER and WER on independently transcribed page sets, layout and punctuation error analysis. Conversational or retrieval systems: citation correctness, answer faithfulness, refusal/abstention quality and harmful-error rate.

Report dataset size, sampling method, label distribution, split rules, evaluation source, model and software version, hardware where relevant, baseline, confidence/uncertainty where appropriate, and error examples that are authorized to share. Never use training-set scores, synthetic smoke tests or aggregate structural counts as evidence of real-world language proficiency. Publish negative findings and known failures with improvements, not just the best scores.

FAIR principles support discoverability, access rules, interoperability and reuse (Wilkinson et al., 2016). The CARE principles provide a complementary governance lens focused on collective benefit, authority, responsibility and ethics (Global Indigenous Data Alliance). ZRI uses these as design guidance, not a claim of certification or representation of all communities. Dataset and model cards provide practical ways to expose limitations and metadata.

## 8. Licensing, contribution and academic citation

Use MIT for expressly designated software owned or licensed for that purpose. Use CC BY 4.0 where rights holders elect open attribution-based reuse, including applicable commercial uses. Use CC BY-NC 4.0 for designated community educational materials whose authorized scope excludes commercial use. Other independently sourced content retains its own license or permission. Do not apply the project's general license to third-party material, or describe a noncommercial restriction as an open-source software license.

This original policy white paper is made available for attributed noncommercial reuse under CC BY-NC 4.0; linked third-party works retain their own terms. Technical exchange templates explicitly marked CC BY 4.0 may be reused for interoperability subject to their stated license. Citation is encouraged for both academic and public use. Institutional affiliation is not endorsement.

Recommended citation: Zomi Research Institute. (2026). A Living Language, A Shared Future: Zomi Language and Literature - A Public-Benefit Research and AI Infrastructure White Paper (Version 1.0). https://github.com/disciplesian/zomi-standard-grammar-tools. Cite the exact repository file revision for reproducibility. A DOI may be assigned through a future archival release, but none is asserted here.

Community contributors should submit only authorized materials, specify intended use, record provenance, and receive attribution according to their preferences and applicable rights. Contribution forms should offer separate permission choices, including public publishing, AI training and commercial licensing; never infer all from one acceptance. A correction or withdrawal route must be documented. Acknowledge contributions and provide community-facing explanations of how resources are used.

## 9. Implementation roadmap and accountability

Stage A: maintain the public code preview, documentation, test fixtures, schema guide, source registry and interoperable templates. Make the public demo accessible and clarify boundaries. Stage B: curate small, genuinely licensed, human-reviewed releases in multiple domains; collect independent linguistic evaluation and record initial baselines. Stage C: publish reproducible tokenizer, POS, translation, speech and OCR research models only where training and distribution rights and results are documented. Stage D: expand institution-facing services, teaching materials, multilingual access, correction workflows and provider cooperation. Each progression depends on evidence, not a calendar promise.

Publish a release status matrix that distinguishes implemented, experimental, pending evaluation, and restricted. Assign maintainers, rights stewards, editorial reviewers and release approvers. Maintain a versioned change log and periodic public summary of authorized contributions, quality metrics, corrections and community benefits. Progress indicators should show measured results and denominators rather than invented readiness scores.

Success is measured by responsible reuse, more people learning and using Zomi, the preservation of diverse literature and recordings, improved independently measured language technology, and sustainable community participation. The Institute's aspiration is to amplify the voices of Zomi people, not to claim ownership of those voices.

## References and resources

1. Wilkinson, M. D., et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. Scientific Data, 3, 160018. https://doi.org/10.1038/sdata.2016.18
2. Global Indigenous Data Alliance. CARE Principles for Indigenous Data Governance. https://www.gida-global.org/careprinciples
3. NIST. AI Risk Management Framework, Core. https://airc.nist.gov/airmf-resources/airmf/5-sec-core/
4. W3C. Data Catalog Vocabulary (DCAT), Version 3. https://www.w3.org/TR/vocab-dcat/
5. W3C. Web Content Accessibility Guidelines (WCAG) 2.2. https://www.w3.org/TR/WCAG22/
6. Hugging Face. Dataset Cards. https://huggingface.co/docs/hub/datasets-cards
7. Hugging Face. Model Cards. https://huggingface.co/docs/hub/model-cards
8. Creative Commons. Attribution 4.0 and Attribution-NonCommercial 4.0 license information. https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/licenses/by-nc/4.0/
9. Meta research. Omnilingual ASR repository (provider research resource, not evidence of a ZRI partnership). https://github.com/facebookresearch/omnilingual-asr
10. Google Cloud. Cloud Translation language support (consult current provider documentation for applicable support and submission pathways). https://docs.cloud.google.com/translate/docs/languages
11. Zomi Research Institute. Zomi Standard Grammar Tools (public code preview). https://github.com/disciplesian/zomi-standard-grammar-tools
12. Zomi Research Institute. Interactive structure checker. https://huggingface.co/spaces/ZomiLanguage/zomi-standard-grammar-tools

Institutional websites: https://zomiresearch.com and https://zomilanguage.com.
