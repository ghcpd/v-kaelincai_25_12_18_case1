# Issue Project - Fixed Version

This repository contains a fixed version of the minimal Flask-based registration project that had cross-browser date format compatibility issues.

What changed:
- Fixed `validate_birth_date()` in `src/validators.py` to accept ISO (`YYYY-MM-DD`), US (`MM/DD/YYYY`) and European (`DD/MM/YYYY`) date formats.
- Kept the API contract and tests unchanged.

Run the test suite:

```bash
pip install -r requirements.txt
pytest tests/ -v
```

All tests should pass (15/15).
