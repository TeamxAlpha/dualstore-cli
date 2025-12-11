import time

def benchmark_write(db_func, n=1000):
    start = time.time()
    for _ in range(n):
        db_func()
    end = time.time()
    return end - start
