from http.server import HTTPServer, BaseHTTPRequestHandler
import json


class TestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        response = {"message": "Hello from test server!", "path": self.path}
        self.wfile.write(json.dumps(response).encode())
        print(f"Served: {self.path}")

    def log_message(self, format, *args):
        pass


print("Test server running on port 8080...")
HTTPServer(("localhost", 8080), TestHandler).serve_forever()
