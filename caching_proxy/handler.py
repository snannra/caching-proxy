"""HTTP request handler with caching support"""

from http.server import BaseHTTPRequestHandler
from urllib.parse import urljoin
import urllib.request
import urllib.error
import json


class ProxyHandler(BaseHTTPRequestHandler):
    """HTTP request handler with caching support"""

    cache_manager = None
    origin_url = None

    def do_GET(self):
        """Handle GET requests"""
        self._handle_request("GET")

    def do_POST(self):
        """Handle POST requests"""
        self._handle_request("POST")

    def do_PUT(self):
        """Handle PUT requests"""
        self._handle_request("PUT")

    def do_DELETE(self):
        """Handle DELETE requests"""
        self._handle_request("DELETE")

    def _handle_request(self, method):
        """Core request handling with caching logic"""
        target_url = urljoin(self.origin_url, self.path)

        # Check cache for GET requests only
        if method == "GET":
            cached_response = self.cache_manager.get(target_url, method)
            if cached_response:
                self._send_cached_response(cached_response)
                return

        # Forward request to origin server
        try:
            self._forward_request(method, target_url)
        except Exception as e:
            self._send_error_response(str(e))

    def _forward_request(self, method, target_url):
        """Forward request to origin server and cache if applicable"""
        try:
            headers = {key: value for key, value in self.headers.items()}
            headers["User-Agent"] = (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
            )

            body = None
            if method in ["POST", "PUT"]:
                content_length = int(self.headers.get("Content-Length", 0))
                if content_length > 0:
                    body = self.rfile.read(content_length)

            req = urllib.request.Request(
                target_url, data=body, headers=headers, method=method
            )

            with urllib.request.urlopen(req, timeout=30) as response:
                status_code = response.status
                response_headers = response.headers
                response_body = response.read()

                if method == "GET" and 200 <= status_code < 300:
                    self.cache_manager.set(
                        target_url, method, status_code, response_headers, response_body
                    )

                self.send_response(status_code)

                for header, value in response_headers.items():
                    if header.lower() not in ["connection", "transfer-encoding"]:
                        self.send_header(header, value)

                self.send_header("X-Cache", "MISS")
                self.end_headers()
                self.wfile.write(response_body)

                print(f"[{method}] {target_url} - {status_code} (MISS)")

        except urllib.error.HTTPError as e:
            self.send_response(e.code)
            self.send_header("X-Cache", "MISS")
            self.end_headers()
            self.wfile.write(e.read())
            print(f"[{method}] {target_url} - {e.code} (ERROR)")

        except urllib.error.URLError as e:
            self._send_error_response(f"Connection error: {str(e.reason)}")

    def _send_cached_response(self, cached_data):
        """Send cached response to client"""
        self.send_response(cached_data["status_code"])

        for header, value in cached_data["headers"].items():
            if header.lower() not in ["connection", "transfer-encoding"]:
                self.send_header(header, value)

        self.send_header("X-Cache", "HIT")
        self.end_headers()

        body = cached_data["body"]
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.wfile.write(body)

        print(f"[GET] {cached_data['url']} - {cached_data['status_code']} (HIT)")

    def _send_error_response(self, message):
        """Send error response"""
        self.send_response(502)
        self.send_header("Content-Type", "application/json")
        self.send_header("X-Cache", "MISS")
        self.end_headers()
        error_body = json.dumps({"error": message}).encode()
        self.wfile.write(error_body)
        print(f"[ERROR] {message}")

    def log_message(self, format, *args):
        """Suppress default logging"""
        pass
