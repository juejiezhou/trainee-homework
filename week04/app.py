import json
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

conn = sqlite3.connect("todos.db")
conn.execute(
    "CREATE TABLE IF NOT EXISTS todos ("
    "id INTEGER PRIMARY KEY AUTOINCREMENT, "
    "title TEXT NOT NULL"
    ")"
)
conn.commit()


class Handler(BaseHTTPRequestHandler):
    def send_json(self, code, data):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

        def do_GET(self):
        u = urlparse(self.path)
        if u.path != "/todos":
            return self.send_json(404, {"error": "not found"})

        q = parse_qs(u.query, encoding="utf-8").get("q", [None])[0]
        if q:
            rows = conn.execute(
                "SELECT id, title FROM todos WHERE title LIKE ?",
                (f"%{q}%",),
            ).fetchall()
            if not rows:
                return self.send_json(404, {"error": "not found"})
        else:
            rows = conn.execute("SELECT id, title FROM todos").fetchall()

        self.send_json(200, [{"id": r[0], "title": r[1]} for r in rows])

    def do_POST(self):
        if urlparse(self.path).path != "/todos":
            return self.send_json(404, {"error": "not found"})

        length = int(self.headers.get("Content-Length", 0))
        try:
            data = json.loads(self.rfile.read(length))
            title = data["title"]
            if not isinstance(title, str) or not title.strip():
                raise ValueError
        except Exception:
            return self.send_json(400, {"error": "bad request"})

        cur = conn.execute("INSERT INTO todos (title) VALUES (?)", (title.strip(),))
        conn.commit()
        self.send_json(201, {"id": cur.lastrowid, "title": title.strip()})

if __name__ == "__main__":
    print("http://127.0.0.1:8000")
    HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()

