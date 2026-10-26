import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor


def compute(n):
    total = 0
    for i in range(n):
        total += i * i

    return total


N = 2_000_000
TASKS = 8


def benchmark(label, executor=None):
    start = time.perf_counter()

    if executor is None:
        results = [compute(N) for _ in range(TASKS)]
    else:
        with executor(max_workers=4) as pool:
            results = list(pool.map(compute, [N] * TASKS))

    elapsed = time.perf_counter() - start
    print(f"{label}: {elapsed:.3f}s")
    return elapsed, results


if __name__ == "__main__":
    sequential_time, a = benchmark("Sequential")
    thread_time, b = benchmark("Threads", ThreadPoolExecutor)
    process_time, c = benchmark("Processes", ProcessPoolExecutor)

    assert a == b == c

    print(f"Thread speedup: {sequential_time / thread_time:.2f}x")
    print(f"Process speedup: {sequential_time / process_time:.2f}x")
