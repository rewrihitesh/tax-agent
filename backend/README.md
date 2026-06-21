# Backend

Home for deterministic rule engines, validation, tax calculations, data lineage, and filing package generation.

## Current Implementation

- `tax_agent/itr1_eligibility.py` implements the first deterministic AY 2026-27 ITR-1 eligibility evaluator.

Current boundary:

- No document parsing.
- No tax calculation.
- No old vs new regime comparison.
- No filing package generation.
- No agent workflow.

Run the current tests from the repository root with:

```powershell
python -m unittest discover -s tests
```