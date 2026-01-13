"""
Caching utilities using Redis and in-memory cache
"""
import functools
import json
from typing import Any, Callable, Optional
import hashlib


class CacheManager:
    """Manages caching with Redis fallback to in-memory"""
    
    def __init__(self, redis_client=None, default_ttl: int = 3600):
        """
        Initialize cache manager
        
        Args:
            redis_client: Redis client instance (optional)
            default_ttl: Default time-to-live in seconds
        """
        self.redis = redis_client
        self.default_ttl = default_ttl
        self._memory_cache = {}
    
    def get(self, key: str) -> Optional[Any]:
        """Get value from cache"""
        if self.redis:
            try:
                value = self.redis.get(key)
                if value:
                    return json.loads(value)
            except Exception:
                pass
        
        return self._memory_cache.get(key)
    
    def set(self, key: str, value: Any, ttl: int = None) -> bool:
        """Set value in cache"""
        ttl = ttl or self.default_ttl
        
        if self.redis:
            try:
                self.redis.setex(
                    key,
                    ttl,
                    json.dumps(value, default=str)
                )
                return True
            except Exception:
                pass
        
        self._memory_cache[key] = value
        return True
    
    def delete(self, key: str) -> bool:
        """Delete value from cache"""
        if self.redis:
            try:
                self.redis.delete(key)
            except Exception:
                pass
        
        self._memory_cache.pop(key, None)
        return True
    
    def clear(self) -> bool:
        """Clear all cache"""
        if self.redis:
            try:
                self.redis.flushdb()
            except Exception:
                pass
        
        self._memory_cache.clear()
        return True


def cache_key(*args, **kwargs) -> str:
    """Generate cache key from function arguments"""
    key_data = json.dumps({"args": args, "kwargs": kwargs}, sort_keys=True, default=str)
    return hashlib.md5(key_data.encode()).hexdigest()


def cached(ttl: int = 3600, key_prefix: str = ""):
    """
    Decorator to cache function results
    
    Args:
        ttl: Time-to-live in seconds
        key_prefix: Prefix for cache key
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Generate cache key
            key = f"{key_prefix}:{func.__name__}:{cache_key(*args, **kwargs)}"
            
            # Try to get from cache
            cache_manager = getattr(wrapper, '_cache_manager', None)
            if cache_manager:
                cached_value = cache_manager.get(key)
                if cached_value is not None:
                    return cached_value
            
            # Execute function
            result = func(*args, **kwargs)
            
            # Store in cache
            if cache_manager and result is not None:
                cache_manager.set(key, result, ttl)
            
            return result
        
        return wrapper
    return decorator


# Global cache manager instance
_cache_manager: Optional[CacheManager] = None


def init_cache(redis_client=None, default_ttl: int = 3600):
    """Initialize global cache manager"""
    global _cache_manager
    _cache_manager = CacheManager(redis_client, default_ttl)
    return _cache_manager


def get_cache() -> CacheManager:
    """Get global cache manager instance"""
    global _cache_manager
    if _cache_manager is None:
        _cache_manager = CacheManager()
    return _cache_manager
