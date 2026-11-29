<!-- Written by Euron Code after each task. It is rewritten automatically: put your own rules in
     another file in .euron/rules/. -->

# Learned in this project

<<<<<<< HEAD
- Tests: `python -m pytest -q 2>&1` works here (passed 5x, last 2026-11-29). Use it to verify changes.
- Tests: `python -m pytest tests/test_main.py -v 2>&1` works here (passed 1x, last 2026-11-29). Use it to verify changes.
=======
- Tests: `python -m pytest tests/test_main.py -q` works here (passed 2x, last 2026-11-17). Use it to verify changes.
- Tests: `python -m pytest tests/test_main.py -v` works here (passed 1x, last 2026-11-17). Use it to verify changes.
>>>>>>> 036e18f1951158c84ad33b557d69ef35124ae3b3

## Security (from .euron/security/assessment.md)
- This code base has had: html inserted without escaping (xss) (SEC050). Render text, or sanitise the HTML (DOMPurify / bleach) before inserting it. Do not add more; fix the existing ones when you touch those files.
