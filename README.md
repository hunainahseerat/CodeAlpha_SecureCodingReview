# CodeAlpha_SecureCodingReview

This repository contains a one-page secure coding review and small sample code demonstrating vulnerabilities and fixes.

## Contents
- `secure_code_review.md` — one-page review with findings and fixes.
- `vulnerable/app.py` — small vulnerable example (command injection & SQL concat).
- `fixed/app.py` — safer implementation with validation and parameterized queries.

## How to use
1. Inspect `secure_code_review.md` for findings.
2. Review `vulnerable/app.py` to see insecure patterns.
3. Review `fixed/app.py` for recommended fixes.

**Do not run the vulnerable code with untrusted input on production systems.**
