# Beginner Explanatory Guide: SEC-304: Find and Fix Memory Leak in Cache Service

> **Task Type**: Product Task  
> **Domain/Focus**: Python fundamentals, Memory Management, Caching Mechanisms

---

## 1. The Goal (In-Depth Beginner Explanation)

### The Core Problem
The task at hand addresses a critical issue within the cache service of an application, where memory consumption increases uncontrollably over time. Currently, the cache service does not implement any eviction policy, meaning that once data is stored in the cache, it remains there indefinitely. This leads to a situation where, after 24 hours, the cache consumes 4GB of memory, and after 48 hours, the server runs out of memory (OOM - Out Of Memory). This is problematic because it can cause the application to crash, leading to downtime and a poor user experience.

Fixing this memory leak is essential for maintaining the performance and reliability of the application. Users expect the application to run smoothly without interruptions, and excessive memory usage can lead to slow response times or complete service failures. By implementing a maximum cache size with an eviction policy (specifically, Least Recently Used or LRU), we can ensure that the cache operates efficiently, freeing up memory by removing old or unused entries.

### Jargon Buster (Key Terms Explained)
* **Memory Leak**: A memory leak occurs when a program allocates memory but fails to release it back to the system after it is no longer needed. For example, if a cache service keeps adding new entries without removing old ones, it will eventually consume all available memory, leading to performance issues or crashes.

* **Eviction Policy**: An eviction policy is a strategy used to determine which items to remove from a cache when it reaches its maximum capacity. For instance, the Least Recently Used (LRU) policy removes the least recently accessed items first, ensuring that frequently used data remains available while freeing up space for new data.

* **TTL (Time To Live)**: TTL is a mechanism that defines how long a cached item should remain valid before it is considered expired. For example, if an item has a TTL of 300 seconds, it will be removed from the cache after 5 minutes, ensuring that stale data does not persist.

* **Cache Hit and Miss**: A cache hit occurs when a requested item is found in the cache, while a cache miss happens when the item is not found. For example, if a user requests data that is already stored in the cache, it is a hit; if the data is not present, it is a miss.

### Expected Outcome
After implementing the solution, the cache service should behave as follows:

**Before**: 
- The cache grows indefinitely, consuming excessive memory.
- Expired entries remain in the cache, leading to stale data being returned.
- Cache statistics report zero evictions, indicating that no data is being removed.

**After**: 
- The cache has a defined maximum size, and when this limit is reached, the least recently used entries are evicted.
- Expired entries are automatically cleaned up, ensuring that only valid data is returned.
- Cache statistics accurately reflect the current state, including the number of evictions.

---

## 2. Related Coding Concepts & Syntax (50% Theory, 50% Practice)

### Concept 1: Caching Mechanisms
#### 📘 Theoretical Overview (50%)
* **Why it exists**: Caching is a technique used to store frequently accessed data in a temporary storage area (the cache) to improve performance. Without caching, every request for data would require fetching it from a slower storage medium, such as a database or an external API, which can significantly slow down application performance.

* **Key Mechanisms**: Caching works by storing copies of data that are expensive to retrieve. When a request for data is made, the cache is checked first. If the data is found (a cache hit), it is returned immediately. If not found (a cache miss), the data is retrieved from the original source, stored in the cache for future requests, and then returned.

#### 💻 Syntax & Practical Examples (50%)
* **Language Syntax**:
  ```python
  class CacheService:
      def __init__(self, max_size=1000):
          self.cache = {}
          self.max_size = max_size

      def set(self, key, value):
          if len(self.cache) >= self.max_size:
              self.evict()
          self.cache[key] = value

      def evict(self):
          # Logic to remove the least recently used item
          pass
  ```

* **Real-World Application**:
  ```python
  cache = CacheService(max_size=3)
  cache.set('key1', 'value1')  # Adds to cache
  cache.set('key2', 'value2')  # Adds to cache
  cache.set('key3', 'value3')  # Adds to cache
  cache.set('key4', 'value4')  # Evicts the least recently used item (key1)
  print(cache.cache)  # Output: {'key2': 'value2', 'key3': 'value3', 'key4': 'value4'}
  ```

---

## 3. Step-by-Step Logic & Walkthrough

1. **Step 1: Locate and Analyze the Target File**
   * Navigate to the `cacheService.py` file within the `p-w11-task-06` folder.
   * Focus on the `set`, `cleanup_expired`, and `get_stats` methods, as these are where the memory leak and eviction logic need to be implemented.

2. **Step 2: Input Verification & Validation**
   * Ensure that the `max_size` parameter is set correctly when initializing the `CacheService`. Check for edge cases, such as setting a negative or zero maximum size.

3. **Step 3: Core Implementation / Modification**
   * Modify the `set` method to check if the cache size exceeds `max_size`. If it does, implement the LRU eviction logic to remove the least recently used item.
   * Update the `cleanup_expired` method to correctly remove expired entries by iterating through the cache and checking the expiration time.
   * Ensure that the `get_stats` method accurately reflects the number of evictions.

4. **Step 4: Output Verification & Testing**
   * Run the tests in `test_cache.py` to verify that the cache behaves as expected. Ensure that all tests pass, particularly those related to eviction and expired entries.

---

## 4. Detailed Walkthrough of Test Cases

### Test Case 1: Standard / Success Case
* **Description**: This test checks whether the cache enforces the maximum size limit correctly.
* **Inputs**:
  ```json
  {
    "max_size": 3,
    "keys": ["key0", "key1", "key2", "key3"]
  }
  ```
* **Step-by-Step Execution Trace**:
  1. A `CacheService` instance is created with a `max_size` of 3.
  2. The `set` method is called four times with keys `key0`, `key1`, `key2`, and `key3`.
  3. When `key3` is added, the cache exceeds its maximum size, triggering the eviction logic.
  4. The least recently used item (`key0`) is removed from the cache.
* **Expected Output**: The cache should contain only three items: `{'key1': ..., 'key2': ..., 'key3': ...}`.

### Test Case 2: Edge Case / Validation Fail
* **Description**: This test checks the behavior of the cache when trying to retrieve an expired entry.
* **Inputs**:
  ```json
  {
    "key": "expired_key",
    "ttl": 0
  }
  ```
* **Step-by-Step Execution Trace**:
  1. A `CacheService` instance is created with a `default_ttl` of 0.
  2. The `set` method is called with `expired_key` and a TTL of 0.
  3. After a short delay, the `get` method is called to retrieve `expired_key`.
  4. The `cleanup_expired` method is invoked, which detects that `expired_key` has expired and removes it from the cache.
* **Expected Output**: The result of the `get` method should be `None`, indicating that the expired entry is not returned.