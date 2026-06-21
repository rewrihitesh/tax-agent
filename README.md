# tax-agent

AI-assisted Indian Income Tax Filing Agent.

This repository is being shaped around a human-in-the-loop tax filing workflow
for resident individuals, starting from official tax documents and taxpayer
uploads, then using deterministic rules for eligibility, validation, and tax
calculation.

The highest-priority project document is [docs/PROJECT_SCOPE.md](docs/PROJECT_SCOPE.md).
Product, architecture, research, and implementation decisions should derive from
that scope.

## Current status

The project has completed the pre-implementation groundwork for the first Phase 1
slice and now includes the first deterministic backend evaluator:

- AY 2026-27 ITR-1 eligibility evaluator
- Fixture-backed unit tests for the evaluator

The project structure is in place for:

- `agent/`
- `backend/`
- `frontend/`
- `tests/`
- `datasets/`
- `docs/`

The existing tax calculation utilities remain in their original folders for now
and can be folded into the backend later once research clarifies the deterministic
rule-engine design.

Run the current test suite with:

```powershell
python -m unittest discover -s tests -v
```

---

## Important notice

- **This repo is licensed under AGPL-3.0-or-later.** See the LICENSE file in
the repo root.

- **This repo is distributed in the hope that it will be useful, but WITHOUT
ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
FOR A PARTICULAR PURPOSE.**

- **NOBODY else but you, and ONLY you, are responsible for your ITR filing.**

- This is an auditable open-source repo. **Your use of this repo implies you
understand the code and you have nobody else to blame.**

- Please open PRs whenever you can so that the code improves for everyone.

## Data handling

Do not store real taxpayer data in this repository, even under gitignored paths.

Use only synthetic or sanitized fixtures in the repo. See [docs/DATA_HANDLING.md](docs/DATA_HANDLING.md).

---
