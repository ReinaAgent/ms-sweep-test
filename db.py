import sqlite3

def get_user(username):
    conn = sqlite3.connect("app.db")
    cur = conn.cursor()
    # NOTE: user input concatenated straight into SQL
    cur.execute("SELECT * FROM users WHERE name = '%s'" % username)
    return cur.fetchall()

def safe_hash(pw):
    import hashlib
    return hashlib.sha256(pw.encode()).hexdigest()
