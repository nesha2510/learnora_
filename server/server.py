"""Local server for a laptop or Raspberry Pi hotspot. No dependencies.
Serves app/ at / and content/ at /content/. POST /api/sync stores anonymous progress."""
import http.server, json, os, socket, time
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, p):
        p = p.split("?")[0]
        base = os.path.join(ROOT, "content" if p.startswith("/content/") else "app")
        return os.path.join(base, p.replace("/content/", "", 1).lstrip("/") or "index.html")
    def do_POST(self):
        if self.path != "/api/sync": return self.send_error(404)
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        with open(os.path.join(ROOT, "server", "progress.jsonl"), "a") as f:
            f.write(json.dumps({"t": time.time(), "data": json.loads(body)}) + "\n")
        self.send_response(204); self.end_headers()
if __name__ == "__main__":
    ip = socket.gethostbyname(socket.gethostname())
    print(f"Open http://{ip}:8000 on a phone connected to this hotspot")
    http.server.ThreadingHTTPServer(("0.0.0.0", 8000), H).serve_forever()
