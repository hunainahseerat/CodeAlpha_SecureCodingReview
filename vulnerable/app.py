# vulnerable/app.py
import os
import sqlite3

# --- insecure DNS lookup
def dns_lookup(host):
    # BAD: concatenates user input into shell command
    cmd = "nslookup " + host
    print("Running (vulnerable):", cmd)
    os.system(cmd)   # vulnerable to command injection

# --- insecure DB query
def get_user_by_id(db_path, user_id):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    # BAD: string concatenation into SQL query
    query = "SELECT * FROM users WHERE id = " + user_id
    print("Query (vulnerable):", query)
    cursor.execute(query)   # vulnerable to SQL injection
    rows = cursor.fetchall()
    conn.close()
    return rows

if __name__ == "__main__":
    # Example usage (do NOT run with untrusted input)
    # dns_lookup("example.com") 
    # get_user_by_id("test.db", "1")
    pass
