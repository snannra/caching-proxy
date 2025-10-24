"""HTTP server implementation"""

import sys
from http.server import HTTPServer
from urllib.parse import urlparse
from .cache import CacheManager
from .handler import ProxyHandler


def start_server(port, origin):
    """Start the caching proxy server"""
    parsed = urlparse(origin)
    if not parsed.scheme or not parsed.netloc:
        print(f"Error: Invalid origin URL: {origin}")
        sys.exit(1)

    cache_manager = CacheManager()

    ProxyHandler.cache_manager = cache_manager
    ProxyHandler.origin_url = origin

    server = HTTPServer(("localhost", port), ProxyHandler)

    print(f"✓ Caching proxy server started on port {port}")
    print(f"✓ Forwarding requests to {origin}")
    print(f"✓ Cache directory: {cache_manager.cache_dir.absolute()}")
    print("\nPress Ctrl+C to stop the server\n")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n\n✓ Server stopped")
        server.shutdown()
