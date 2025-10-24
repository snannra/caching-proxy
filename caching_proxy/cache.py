"""Cache management for HTTP responses"""

import hashlib
import json
import shutil
from pathlib import Path
from datetime import datetime


class CacheManager:
    """Manages caching of HTTP responses"""

    def __init__(self, cache_dir=".cache"):
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(exist_ok=True)
        self.metadata_file = self.cache_dir / "metadata.json"
        self._load_metadata()

    def _load_metadata(self):
        """Load cache metadata from disk"""
        if self.metadata_file.exists():
            with open(self.metadata_file, "r") as f:
                self.metadata = json.load(f)
        else:
            self.metadata = {}

    def _save_metadata(self):
        """Save cache metadata to disk"""
        with open(self.metadata_file, "w") as f:
            json.dump(self.metadata, f, indent=2)

    def _get_cache_key(self, url, method="GET"):
        """Generate a unique cache key for a request"""
        key_string = f"{method}:{url}"
        return hashlib.md5(key_string.encode()).hexdigest()

    def get(self, url, method="GET"):
        """Retrieve cached response if available"""
        cache_key = self._get_cache_key(url, method)

        if cache_key not in self.metadata:
            return None

        cache_file = self.cache_dir / f"{cache_key}.cache"
        if not cache_file.exists():
            return None

        with open(cache_file, "rb") as f:
            cached_data = json.load(f)

        return cached_data

    def set(self, url, method, status_code, headers, body):
        """Store response in cache"""
        cache_key = self._get_cache_key(url, method)
        cache_file = self.cache_dir / f"{cache_key}.cache"

        cached_data = {
            "url": url,
            "method": method,
            "status_code": status_code,
            "headers": dict(headers),
            "body": body.decode("utf-8", errors="ignore")
            if isinstance(body, bytes)
            else body,
            "cached_at": datetime.now().isoformat(),
        }

        with open(cache_file, "w") as f:
            json.dump(cached_data, f)

        self.metadata[cache_key] = {
            "url": url,
            "method": method,
            "cached_at": cached_data["cached_at"],
        }
        self._save_metadata()

    def clear(self):
        """Clear all cached data"""
        if self.cache_dir.exists():
            shutil.rmtree(self.cache_dir)
            self.cache_dir.mkdir(exist_ok=True)
            self.metadata = {}
            print("Cache cleared successfully")
