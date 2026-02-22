"""Cache key generator. Clean file."""
import hashlib
def cache_key(*args):
    return hashlib.md5(':'.join(str(a) for a in args).encode()).hexdigest()
