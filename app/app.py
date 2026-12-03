import json
from http.server import BaseHTTPRequestHandler, HTTPServer

class AppHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            status, data = 200, {"status": "healthy"}
        elif self.path == "/":
            status, data = 200, {
                "application": "Assignment 6 CI/CD Capstone",
                "status": "running",
                "version": "1.0.0"
            }
        else:
            status, data = 404, {"error": "Not found"}

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

def run():
    HTTPServer(("0.0.0.0", 8000), AppHandler).serve_forever()

if __name__ == "__main__":
    run()
