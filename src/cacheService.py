from datetime import datetime, timedelta
from collections import OrderedDict

class CacheService:
    def __init__(self, max_size=1000, default_ttl=300):
        self.cache = {}
        self.max_size = max_size
        self.default_ttl = default_ttl
        self.hits = 0
        self.misses = 0
        self.evictions = 0

    def get(self, key):
        if key in self.cache:
            entry = self.cache[key]
            # Returns stale data even after TTL expires
            self.hits += 1
            return entry['value']
        self.misses += 1
        return None

    def set(self, key, value, ttl=None):
        ttl = ttl or self.default_ttl
        self.cache[key] = {
            'value': value,
            'expires_at': datetime.now() + timedelta(seconds=ttl),
            'created_at': datetime.now(),
        }
        # Cache grows without bound — this is the memory leak

    def delete(self, key):
        if key in self.cache:
            del self.cache[key]
            return True
        return False

    def cleanup_expired(self):
        # Also, the comparison is wrong — uses < instead of >
        now = datetime.now()
        for key in self.cache:
            if self.cache[key]['expires_at'] < now:
                del self.cache[key]  # Can't modify dict during iteration!

    def get_stats(self):
        return {
            'size': len(self.cache),
            'max_size': self.max_size,
            'hits': self.hits,
            'misses': self.misses,
            'evictions': self.evictions,
            'hit_rate': self.hits / (self.hits + self.misses) if (self.hits + self.misses) > 0 else 0,
        }
