# Public-benefit data governance and responsible release policy

Version 1.0 | Zomi Research Institute | CC BY-NC 4.0 for this original policy text.

Apply the common ZRI white paper in every participating project. The institution is
a steward and publisher; it is not a blanket rights holder for Zomi literature.

## Decision matrix

| Class | Examples | Default | Release condition |
| --- | --- | --- | --- |
| Public code | Licensed utilities, schemas, synthetic tests | Public candidate | Code/asset rights, review, tests, clean history |
| Public literature/data | Authorized articles, approved lexical records | Private until reviewed | Specific redistribution license and attribution |
| Research-only | Corpus source files, contested annotations | Restricted | Separate authorization; no public release by inference |
| Sensitive | Consented recordings, cultural restrictions, private histories | Restricted | Minimize, consult custodians, explicit documented permissions |
| Personal/secret | Contact details, keys, receipts, reviewer credentials | Private | Never include in public release packages |

For each source distinguish storage, extraction, evaluation, training,
redistribution, commercial use and model distribution. A reviewed answer is not a
rights receipt; a signed rights receipt does not establish linguistic accuracy.
The person responsible for rights verifies the actual source and scope, not merely
a boolean field. A contributor may decline any optional use.

## Required publication review

- Source and version provenance: stable ID, source hash, edition, locator, attribution.
- Rights: source-specific license or permissions with evidence bound to artifact.
- Linguistic review: exact revision, qualified reviewer(s), alternatives, rationale.
- Privacy: inspect raw files, metadata, derivatives, licenses, logs and Git history.
- Reproducibility: immutable inventory, test logs, dependency specification,
  documented splits, version and load instructions.
- Independent evaluation: hold out related sources, speakers and near-duplicates.
- Approval: authorized owner signs off on exact public candidate after review.
- Publication: separate clean repository, appropriate card and license; verify
  downloaded artifact and links after publishing.

## Privacy and cultural care

Collect only needed fields. Do not require legal names for public contribution
unless separately necessary and justified. Keep consent records and rights evidence
private; use pseudonymous IDs only where appropriate. Acknowledge limits of
anonymization, especially voices. Do not collect children's recordings or private
histories for public release without appropriate safeguarding and permissions.
Respect cultural custodians' restrictions on materials; support corrections,
withdrawal requests, attribution preferences and culturally informed review.

## Safety operations

Maintain least-privilege access, versioned backups, credential separation,
reviewed dependency upgrades and a private security reporting channel.
Avoid external model submission of confidential inputs. Record incidents in a
private log; investigate scope, contain, correct, rotate credentials as needed and
notify appropriate parties under applicable obligations. Publicly communicate
material corrections without exposing personal data. Maintain a retraction notice
with replacement version if possible; already redistributed copies may persist.
No claim of statutory compliance or formal certification follows from this policy.

## Licensing

Software marked MIT is distinct from content. CC BY 4.0 may allow commercial
reuse, while CC BY-NC 4.0 limits use to noncommercial purposes. For AI provider
use, confirm actual license compatibility and obtain separate permission when
needed. Do not relabel third-party licenses or attach restrictions to material
whose license prohibits such additional restrictions. Source-specific rights govern.
Reference: https://creativecommons.org/licenses/by/4.0/ and
https://creativecommons.org/licenses/by-nc/4.0/.

## Dictionary stewardship and access (2026-12-25)
**The Zomi Dictionary master dataset is stewarded by Zomi linguists through the Zomi Research Institute for linguistic research, language preservation, educational advancement, technological innovation and the collective benefit of the Zomi people.**
The complete master dataset and bulk derivatives are restricted from further ZRI distribution unless explicitly reauthorized. Public tooling and synthetic examples may remain available; do not embed protected dictionary data in software, packages, demos or new model handoffs. Existing valid CC BY 4.0 rights are unaffected. Retain historical attribution and release records while separately controlling access to private archives.
