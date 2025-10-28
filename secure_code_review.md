# Secure Coding Review — CodeAlpha
**Reviewer:** [Your Name]  
**Date:** YYYY-MM-DD  
**Scope:** small sample app files in `vulnerable/` showing command execution and database access.

---

## Summary (1 line)
Found high-risk command injection and SQL injection patterns due to unsafe string concatenation with untrusted input; provided fixes and recommendations.

---

## Findings (high → low)

### 1) Command Injection via shell concatenation
- **Location:** `vulnerable/app.py` (function: `dns_lookup()`)
- **Issue:** `os.system("nslookup " + host)` — user-controlled `host` is concatenated into a shell command.
- **Risk / Severity:** **High** — attacker can append `;`, `&&`, `` ` ``, etc. to execute arbitrary OS commands.
- **Evidence:** example input `example.com; ls -al /etc/` will run both `nslookup` and `ls -al /etc/`.
- **Fix:** use argument list APIs (no shell) — e.g. `subprocess.run(["nslookup", host])` and validate the hostname with a whitelist regex.

### 2) SQL Injection via string concatenation
- **Location:** `vulnerable/app.py` (function: `get_user_by_id()`)
- **Issue:** `cursor.execute("SELECT * FROM users WHERE id = " + user_id)`
- **Risk / Severity:** **High** — attacker can change the query (e.g., `1 OR 1=1`) and access/modify data.
- **Fix:** use parameterized queries / prepared statements (e.g., `cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))` in sqlite3).

### 3) Plaintext secrets in code (example)
- **Location:** hypothetical `config` or inline settings
- **Issue:** hard-coded API keys or DB credentials in source.
- **Risk / Severity:** **Medium** — secret leakage if repo is exposed.
- **Fix:** use environment variables or a secret manager and ensure `.gitignore` excludes secret files.

---

## Quick remediation checklist (apply immediately)
- Replace shell string execution with argument-list calls (no shell=True).
- Validate inputs with whitelists (hostname regex, numeric ID checks).
- Use parameterized DB queries.
- Remove secrets from code; use env vars.
- Run static analysis tools (bandit for Python) and dependency checks.
- Run tests for typical exploit patterns and add logging/alerts for suspicious inputs.

---

## Example safe code references
- `subprocess.run(["nslookup", host])` (no shell)
- Parameterized SQL: `cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))`

---

## Conclusion
Fix the two high-severity issues first (command injection and SQL injection). After remediation, re-run a security scan and add input-validation unit tests.
