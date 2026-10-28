import statistics
import time

import numpy as np

WARMUP = 5
REPERITIONS = 10
SIZES = [100, 10_000, 1_000_000]


def basic_python(A, B):
    res = [0] * len(A)
    for i, (a, b) in enumerate(zip(A, B)):
        res[i] = a + b
    return res


def basic_numpy(A, B):
    return A + B


if __name__ == "__main__":

    for N in SIZES:
        print(f"\nBenchmarking N = {N:,}")

        A = [float(i) for i in range(1, N + 1)]
        B = [float(i) for i in range(1, N + 1)]

        A_np = np.array(A, dtype=np.float32)
        B_np = np.array(B, dtype=np.float32)

        python_times = []
        numpy_times = []

        # Verify correctness
        result_python = basic_python(A, B)
        result_numpy = basic_numpy(A_np, B_np)

        assert np.array_equal(result_python, result_numpy), "Results don't match!"

        # Warmup
        for rep in range(WARMUP):
            result_python = basic_python(A, B)
            result_numpy = basic_numpy(A_np, B_np)

        print("Warmup complete.")

        # Repeated measurements
        for rep in range(REPERITIONS):
            start = time.perf_counter()
            result_python = basic_python(A, B)
            elapsed_python = time.perf_counter() - start
            python_times.append(elapsed_python)
            print(f"At lap {rep} measured time was: {elapsed_python:.8f}")

            start = time.perf_counter()
            result_numpy = basic_numpy(A_np, B_np)
            elapsed_numpy = time.perf_counter() - start
            numpy_times.append(elapsed_numpy)
            print(f"At lap {rep} measured time was: {elapsed_numpy:.8f}")

        # Median timing
        median_python_time = statistics.median(python_times)
        median_numpy_time = statistics.median(numpy_times)
        print(f"Median Python time: {median_python_time * 1_000_000:.2f} µs")
        print(f"Median NumPy time: {median_numpy_time * 1_000_000:.2f} µs")
