import os, http.server, socketserver
PORT = int(os.environ.get("PORT", 10000))
HTML = open("index.html", "r", encoding="utf-8").read()

class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        y = self.path.split("?")[0]
        if y == "/ads.txt":
            b = b"google.com, pub-1891402470652561, DIRECT, f08c47fec0942fa0"
            self.send_response(200); self.send_header("Content-Type","text/plain"); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b); return
        elif y == "/robots.txt":
            h = self.headers.get("Host","https://onrender.com")
            b = f"User-agent: *\nAllow: /\nSitemap: https://{h}/sitemap.xml\n".encode("utf-8")
            self.send_response(200); self.send_header("Content-Type","text/plain"); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b); return
        elif y == "/sitemap.xml":
            h = self.headers.get("Host","https://onrender.com")
            b = f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://sitemaps.org"><url><loc>https://{h}/</loc><changefreq>daily</changefreq><priority>1.0</priority></url></urlset>'.encode("utf-8")
            self.send_response(200); self.send_header("Content-Type","application/xml"); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b); return
        b = HTML.encode("utf-8")
        self.send_response(200); self.send_header("Content-Type","text/html; charset=utf-8"); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)

socketserver.ThreadingTCPServer.allow_reuse_address = True
with socketserver.ThreadingTCPServer(("0.0.0.0", PORT), H) as s:
    s.serve_forever()
