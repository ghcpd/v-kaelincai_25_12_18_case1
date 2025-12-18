SOLUTION

What was wrong:
The original `validate_birth_date()` function only attempted to parse dates using the ISO 8601 format (`%Y-%m-%d`). Browsers such as Safari and Firefox may submit date inputs in other common formats (for example, `MM/DD/YYYY` or `DD/MM/YYYY`) when the native `input[type=date]` is not fully supported. This caused valid user input from those browsers to be rejected and registration to fail.

How I fixed it:
I updated `src/validators.py` to attempt parsing the incoming date string with multiple formats: `%Y-%m-%d`, `%m/%d/%Y`, and `%d/%m/%Y`. The validator now strips whitespace, tries each format in turn, and returns a helpful error message if none match. It also preserves the existing range and future-date checks.

Why this solution works:
Trying a short, prioritized list of well-known date formats allows the backend to accept valid dates from different browsers and locales while keeping validation strict enough to catch malformed input. The approach avoids introducing heavy dependencies and keeps behavior deterministic for common ambiguous values (e.g., "05/15/1990" cannot be `DD/MM/YYYY` because `15` is not a valid month).

Testing results:
All tests were kept unchanged and now pass successfully. Running `pytest tests/ -v` reports all tests passing (15 passed in this workspace) verifying both unit and integration tests across supported input formats.
