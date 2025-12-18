# Cross-Browser Form Validation Fix - Minimal Reproduction Project

This repository contains a fixed version of the minimal reproduction that previously rejected non-ISO dates from some browsers (Safari/Firefox).

Key changes:
- `src/validators.py` now accepts ISO (YYYY-MM-DD), US (MM/DD/YYYY) and European (DD/MM/YYYY) date formats.
- Tests were kept unchanged and now all pass.

Quick start:

1. Create a virtual environment and install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate
pip install -r requirements.txt
```

2. Run tests:

```powershell
pytest tests/ -v
```

3. Run the app locally:

```powershell
python src/app.py
```

Visit: http://localhost:5000
