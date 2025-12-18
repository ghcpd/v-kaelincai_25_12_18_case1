Issue Project (fixed)

This is a fixed copy of the original issue_project demonstrating a cross-browser date format validation bug.

What changed:
- Fixed src/validators.py to accept ISO (YYYY-MM-DD), US (MM/DD/YYYY) and European (DD/MM/YYYY) date formats.
- Added SOLUTION.md that explains the fix and rationale.
- All original tests are kept and should pass (17/17).

To run tests:
1. Create a virtualenv and install requirements: pip install -r requirements.txt
2. Run: pytest tests/ -v
