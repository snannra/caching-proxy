# 🚀 Caching Proxy Server

A high-performance HTTP caching proxy server that forwards requests to origin servers and intelligently caches responses to reduce redundant network calls.

## Features

- ✅ Forward HTTP requests to any origin server
- ✅ Intelligent GET request caching
- ✅ Cache hit/miss tracking with `X-Cache` headers
- ✅ Persistent disk-based cache
- ✅ Simple CLI interface
- ✅ Support for multiple HTTP methods

## Installation
```bash
# Clone the repository
git clone https://github.com/yourusername/caching-proxy.git
cd caching-proxy

# Install dependencies
pip install -r requirements.txt

# Install the package
pip install -e .
```

## Usage

### Start the proxy server
```bash
caching-proxy --port 3000 --origin http://dummyjson.com
```

### Make requests
```bash
# First request - fetches from origin (X-Cache: MISS)
curl http://localhost:3000/products

# Second request - serves from cache (X-Cache: HIT)
curl http://localhost:3000/products
```

### Clear cache
```bash
caching-proxy --clear-cache
```

## How It Works

1. Client sends request to proxy server
2. Proxy checks cache for GET requests
3. If cached, returns cached response with `X-Cache: HIT`
4. If not cached, forwards to origin server
5. Caches successful GET responses
6. Returns response with `X-Cache: MISS`

## Project Structure

- `caching_proxy/` - Main package source code
  - `cli.py` - Command-line interface
  - `server.py` - HTTP server implementation
  - `cache.py` - Cache management logic
  - `handler.py` - Request handler
- `tests/` - Unit and integration tests
- `examples/` - Usage examples and scripts

## Technologies Used

- Python 3.8+
- Built-in `http.server` module
- `urllib` for HTTP requests
- JSON-based persistent storage

## Development

### Run tests
```bash
python -m pytest tests/
```

### Run with development mode
```bash
pip install -e .
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - see LICENSE file for details

## Author

Your Name - [GitHub](https://github.com/yourusername)