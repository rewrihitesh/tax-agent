# Data Handling

Date: 2026-06-21

Status: Active policy

## Rule

Do not store real taxpayer data inside this repository, even if the path is gitignored.

This includes:

- ITR PDFs
- Form 16 files
- AIS files
- Form 26AS files
- Prefilled JSON files
- Tax computation PDFs
- Bank statements
- Broker statements
- Any document containing PAN, Aadhaar, address, salary, tax, bank, or investment data

## Allowed In Repo

The repository may contain:

- Synthetic fixtures
- Sanitized examples
- Public official-source excerpts
- Public official-source URLs and checksums
- Documentation that does not identify a real taxpayer

## Not Allowed In Repo

The repository must not contain:

- Real taxpayer source documents
- Real taxpayer derived outputs
- Screenshots of real taxpayer data
- Unredacted official portal exports for a real person

## Local Working Practice

Keep real taxpayer files outside the repository root, for example in a sibling private folder that is not part of git.

If real files are needed for manual experimentation, copy only sanitized learnings back into the repo.

## Git Hygiene

The root `.gitignore` includes broad private-data patterns as a safety net, but `.gitignore` is not the privacy boundary.

Before committing, check that no real taxpayer files are tracked or staged.