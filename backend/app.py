from http.server import BaseHTTPRequestHandler, HTTPServer
import json
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        payload = {"status": "healthy", "service": "backend-api", "network": "app-net", "version": "v2.0"}
        self.wfile.write(json.dumps(payload).encode())
HTTPServer(("0.0.0.0", 5000), Handler).serve_forever()
