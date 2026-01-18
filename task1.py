import random
from collections import OrderedDict
import time

# LRUCache class
class LRUCache:
    def __init__(self, capacity):
        self.cache = OrderedDict()
        self.capacity = capacity

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)

# Functions for no cache
def range_sum_no_cache(array, left, right):
    return sum(array[left:right + 1])

def update_no_cache(array, index, value):
    array[index] = value

# Functions for with cache (using global cache for simplicity in demo)
def range_sum_with_cache(array, left, right):
    key = (left, right)
    val = cache.get(key)
    if val == -1:
        val = sum(array[left:right + 1])
        cache.put(key, val)
    return val

def update_with_cache(array, index, value):
    array[index] = value
    to_del = []
    for key in cache.cache:
        l, r = key
        if l <= index <= r:
            to_del.append(key)
    for k in to_del:
        del cache.cache[k]

# Query generator
def make_queries(n, q, hot_pool=30, p_hot=0.95, p_update=0.03):
    hot = [(random.randint(0, n//2), random.randint(n//2, n-1))
           for _ in range(hot_pool)]
    queries = []
    for _ in range(q):
        if random.random() < p_update:        # ~3% запитів — Update
            idx = random.randint(0, n-1)
            val = random.randint(1, 100)
            queries.append(("Update", idx, val))
        else:                                 # ~97% — Range
            if random.random() < p_hot:       # 95% — «гарячі» діапазони
                left, right = random.choice(hot)
            else:                             # 5% — випадкові діапазони
                left = random.randint(0, n-1)
                right = random.randint(left, n-1)
            queries.append(("Range", left, right))
    return queries

if __name__ == "__main__":
    N = 100000
    Q = 50000
    original_array = [random.randint(1, 100) for _ in range(N)]
    array_no_cache = original_array[:]
    array_with_cache = original_array[:]

    queries = make_queries(N, Q)

    # Without cache
    start_no = time.time()
    for q in queries:
        if q[0] == "Range":
            _, l, r = q
            range_sum_no_cache(array_no_cache, l, r)
        else:
            _, idx, val = q
            update_no_cache(array_no_cache, idx, val)
    end_no = time.time()
    time_no = end_no - start_no

    # With cache
    cache = LRUCache(1000)
    start_with = time.time()
    for q in queries:
        if q[0] == "Range":
            _, l, r = q
            range_sum_with_cache(array_with_cache, l, r)
        else:
            _, idx, val = q
            update_with_cache(array_with_cache, idx, val)
    end_with = time.time()
    time_with = end_with - start_with

    speedup = time_no / time_with if time_with > 0 else 0
    print(f"Без кешу : {time_no:6.2f} c")
    print(f"LRU-кеш  : {time_with:6.2f} c  (прискорення ×{speedup:.1f})")