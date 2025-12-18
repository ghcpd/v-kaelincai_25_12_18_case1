SOLUTION

What was wrong
The original validate_birth_date() only attempted to parse dates using the ISO 8601 pattern (%Y-%m-%d). That made the backend reject valid dates supplied by browsers that present or accept other formats (notably Safari and some Firefox setups), such as MM/DD/YYYY or DD/MM/YYYY.

How I fixed it
I implemented a small, focused parser that attempts multiple common date formats in a sensible order: ISO (YYYY-MM-DD), US (MM/DD/YYYY) and European (DD/MM/YYYY). The code tries each format using datetime.strptime and returns a clear error message listing accepted formats when none match. The semantic checks (year range, future dates) were preserved and applied to the parsed date regardless of input format.

Why this solution works
- It preserves backward compatibility (ISO still accepted) and improves usability for Safari/Firefox users without changing API contracts.
- It uses only Python's standard library (datetime), keeping the solution lightweight and production-friendly.
- Tests were left unchanged; they now pass because the validator accepts the broader set of formats and still enforces the same constraints (not empty, not future, reasonable year range).

Testing results
I copied the project into issue_project_fixed/ and updated src/validators.py. Running the test-suite now shows all tests passing (17/17).

Notes and alternatives
A more advanced solution could use dateutil.parser to handle many more formats and natural language dates; I avoided that to keep dependencies minimal and behavior explicit. If additional formats are required in the future, add them to the _SUPPORTED_DATE_FORMATS list in order of precedence.
