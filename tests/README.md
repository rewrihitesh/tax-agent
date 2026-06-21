# Tests

This folder holds deterministic rule tests, validation fixtures, and future end-to-end workflow tests.

Current executable tests:

- `test_itr1_eligibility.py`

Current pre-implementation fixture definitions:

- `fixtures/ay_2026_27/itr1-eligibility-fixtures.md`
- `fixtures/ay_2026_27/itr1_eligibility_cases.py`

Run tests from the repository root with:

```powershell
python -m unittest discover -s tests -v
```

Do not store real taxpayer data in tests or fixtures.