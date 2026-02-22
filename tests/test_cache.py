import pytest, sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from cacheService import CacheService

class TestCacheService:
    def test_max_size_enforced(self):
        cache = CacheService(max_size=3)
        for i in range(5):
            cache.set(f'key{i}', f'val{i}')
        assert len(cache.cache) <= 3, "Cache should not exceed max_size"

    def test_expired_entries_not_returned(self):
        cache = CacheService(default_ttl=0)
        cache.set('key', 'value', ttl=0)
        time.sleep(0.1)
        result = cache.get('key')
        assert result is None, "Expired entries should not be returned"

    def test_cleanup_doesnt_crash(self):
        cache = CacheService(default_ttl=0)
        cache.set('a', 1, ttl=0)
        cache.set('b', 2, ttl=0)
        time.sleep(0.1)
        cache.cleanup_expired()  # Should not crash
        assert len(cache.cache) == 0

    def test_eviction_counted(self):
        cache = CacheService(max_size=2)
        cache.set('a', 1)
        cache.set('b', 2)
        cache.set('c', 3)  # Should evict one
        assert cache.evictions >= 1, "Evictions should be tracked"
