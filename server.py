import time
from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        start = time.time()
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        end = time.time()
        self.wfile.write(f"{end - start}".encode())

server = HTTPServer(("localhost", 8080), Handler)
print("Server running on http://localhost:8080")
server.serve_forever()
