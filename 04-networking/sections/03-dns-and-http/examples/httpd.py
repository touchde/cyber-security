# A tiny HTTP server that sets a session cookie and security headers, for the headers/cookies demo.
import http.server
class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        if self.path != "/":
            self.send_response(404); self.end_headers(); self.wfile.write(b"not found\n"); return
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.send_header("Set-Cookie", "session=9f2a1c7b4e; HttpOnly; Secure; SameSite=Lax")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Content-Security-Policy", "default-src 'self'")
        self.send_header("Strict-Transport-Security", "max-age=31536000")
        body = b"<h1>Acme Lab</h1>\n"
        self.send_header("Content-Length", str(len(body)))
        self.end_headers(); self.wfile.write(body)
http.server.HTTPServer(("0.0.0.0", 8080), H).serve_forever()
