# Data Handling

Date: 2026-06-21

Status: Active policy

## Rule

Never commit real taxpayer data to this repository. This is absolute: no real taxpayer data may be tracked, staged, or present in git history.

Real taxpayer working files may exist locally only inside the designated gitignored folders described below, and never anywhere else in the working tree.

Real taxpayer data includes:

- ITR PDFs
- Prefilled JSON exports
- Form 16 files
- AIS files
- Form 26AS files
- Tax computation PDFs
- Bank statements
- Broker statements
- Any document or value containing PAN, Aadhaar, date of birth, address, employer name, TAN, salary, tax, bank, or investment data

## Designated Local-Only Folders

These folders are gitignored and may hold real taxpayer working files on your machine. They are local-only and must never be committed:

- `data/` - downloaded official sources and working data
- `itr/` - real taxpayer documents and exports, for example `itr/<fy>/prefill-samples/` for a portal Prefilled JSON export

Keeping a real file here is acceptable only because the folder is gitignored. You may instead keep real files entirely outside the repository root, in a private folder that is not part of git.

## Allowed In Committed Repo

Tracked or committed content may contain only:

- Synthetic fixtures
- Sanitized examples
- Public official-source excerpts
- Public official-source URLs and checksums
- Documentation that does not identify a real taxpayer

## Not Allowed In Committed Repo

Tracked or committed content must never contain:

- Real taxpayer source documents
- Real taxpayer derived outputs
- Screenshots of real taxpayer data
- Unredacted or partially redacted exports for a real person

## Sanitizing Before Sharing

Before any real export is copied into a committed fixture, keep the JSON keys and structure but replace every identifying value, not just name and PAN. At minimum strip or synthesize:

- PAN, Aadhaar, name, father name, date of birth
- Address, PIN code, state code, email, mobile
- Employer names, TANs, employer addresses
- Bank name, account number, IFSC
- Exact salary, perquisite, TDS, deduction, and asset amounts
- Internal portal IDs and processing timestamps

Partial redaction is not enough. An export with only the name and PAN masked, or with an identifier base64-encoded instead of removed, is still real taxpayer data. Redact every field consistently wherever it repeats.

## Git Hygiene

The root `.gitignore` ignores `data/` and `itr/` as a safety net, but `.gitignore` is not the privacy boundary.

Before every commit, confirm no real taxpayer file is tracked or staged, for example with `git status` and `git ls-files`.