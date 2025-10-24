"""Command-line interface for the caching proxy server"""

import argparse
from .server import start_server
from .cache import CacheManager


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Caching Proxy Server - Forward and cache HTTP requests",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  Start proxy server:
    %(prog)s --port 3000 --origin http://dummyjson.com
  
  Clear cache:
    %(prog)s --clear-cache
        """,
    )

    parser.add_argument(
        "--port", type=int, help="Port on which the caching proxy server will run"
    )

    parser.add_argument(
        "--origin",
        type=str,
        help="URL of the server to which requests will be forwarded",
    )

    parser.add_argument(
        "--clear-cache", action="store_true", help="Clear all cached responses"
    )

    args = parser.parse_args()

    # Handle clear cache command
    if args.clear_cache:
        cache_manager = CacheManager()
        cache_manager.clear()
        return

    # Validate arguments for server start
    if not args.port or not args.origin:
        parser.error("--port and --origin are required to start the server")

    # Start server
    start_server(args.port, args.origin)


if __name__ == "__main__":
    main()
