import sqlite3, json, time, os
from pathlib import Path
DB_PATH = Path(os.getenv("SA_DB_PATH", "data/sa_cache.sqlite")).as_posix()
def get_conn():
    Path(DB_PATH).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("CREATE TABLE IF NOT EXISTS pages(url TEXT PRIMARY KEY, fetched_at REAL, status INTEGER, headers TEXT, html TEXT)")
    return conn
def cache_get(url):
    conn = get_conn()
    cur = conn.execute("SELECT fetched_at, status, headers, html FROM pages WHERE url=?", (url,))
    r = cur.fetchone(); conn.close()
    if not r: return None
    return {"fetched_at": r[0], "status": r[1], "headers": json.loads(r[2]), "html": r[3]}
def cache_put(url, status, headers, html):
    conn = get_conn()
    conn.execute("INSERT OR REPLACE INTO pages(url, fetched_at, status, headers, html) VALUES(?,?,?,?,?)",
                 (url, time.time(), status, json.dumps(dict(headers)), html))
    conn.commit(); conn.close()
