# server.py
from http.server import HTTPServer, BaseHTTPRequestHandler

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(b"helloworld")

if __name__ == "__main__":
    # Bind sur 0.0.0.0 pour être accessible depuis l'extérieur (container, etc.)
    HTTPServer(("0.0.0.0", 3000), Handler).serve_forever()
