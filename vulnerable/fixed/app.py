# fixed/app.py
import re
import subprocess
import sqlite3

# Simple hostname whitelist regex (basic)
HOSTNAME_REGEX = re.compile(r'^[A-Za-z0-9]([A-Za-z0-9\-]{0,61}[A-Za-z0-9])?(?:\.[A-Za-z]{2,})*$')

def is_valid_hostname(host):
    return HOSTNAME_REGEX.match(host) is not None

def dns_lookup_safe(host):
    if not is_valid_hostname(host):
        raise ValueError("Invalid hostname")
    # SAFE: pass arguments as list -> no shell interpretation
    print("Running (safe): nslookup", host)
    result = subprocess.run(["nslookup", host], capture_output=True, text=True, timeout=10)
    return result.stdout

def get_user_by_id_safe(db_path, user_id):
    # Validate that user_id is digits only
    if not user_id.isdigit():
        raise ValueError("Invalid user id")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    # SAFE: parameterized query (sqlite uses ? placeholders)
    query = "SELECT * FROM users WHERE id = ?"
    print("Query (safe):", query, "with id=", user_id)
    cursor.execute(query, (user_id,))
    rows = cursor.fetchall()
    conn.close()
    return rows

if __name__ == "__main__":
    # Safe usage examples:
    # print(dns_lookup_safe("example.com"))
    # print(get_user_by_id_safe("test.db", "1"))
    pass
