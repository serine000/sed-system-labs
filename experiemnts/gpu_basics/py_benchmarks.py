import random
import statistics
import time

import numpy as np
import torch

WARMUP = 10
REPERITIONS = 30
SIZES = [100, 10_000, 1_000_000]
methods = ["python", "numpy", "torch"]


def basic_python_addition(A, B):
    res = [0] * len(A)
    for i, (a, b) in enumerate(zip(A, B)):
        res[i] = a + b
    return res


def basic_numpy_addition(A, B):
    return A + B


def basic_tensor_addition(A, B):
    return A + B


def execute(operation, a, b):
    start = time.perf_counter()
    _ = operation(a, b)
    elapsed = time.perf_counter() - start
    return elapsed


if __name__ == "__main__":

    for N in SIZES:
        print(f"\nBenchmarking N = {N:,}")

        A = [float(i) for i in range(1, N + 1)]
        B = [float(i) for i in range(1, N + 1)]

        A_np = np.array(A, dtype=np.float32)
        B_np = np.array(B, dtype=np.float32)

        A_t = torch.tensor(A, dtype=torch.float32)
        B_t = torch.tensor(B, dtype=torch.float32)

        print("---Initial measuremenets---")
        print(A_t.device)
        print(A_t.dtype)
        print(A_t.shape)
        print()

        python_times = []
        numpy_times = []
        torch_times = []

        benchmarks = {
            "python": (basic_python_addition, A, B, python_times),
            "numpy": (basic_numpy_addition, A_np, B_np, numpy_times),
            "torch": (basic_tensor_addition, A_t, B_t, torch_times),
        }

        # Verify correctness
        result_python = basic_python_addition(A, B)
        result_numpy = basic_numpy_addition(A_np, B_np)
        results_torch = basic_tensor_addition(A_t, B_t)

        assert np.array_equal(result_python, result_numpy), "Results don't match!"
        assert np.array_equal(
            results_torch.numpy(), result_numpy
        ), "Results don't match!"

        # Warmup
        for rep in range(WARMUP):
            result_python = basic_python_addition(A, B)
            result_numpy = basic_numpy_addition(A_np, B_np)
            result_torch = basic_tensor_addition(A_t, B_t)

        print("Warmup complete.")
        print()

        # Repeated measurements
        for rep in range(REPERITIONS):
            random.shuffle(methods)

            for method in methods:
                fct, input_A, input_B, timing_list = benchmarks[method]
                elapsed = execute(fct, input_A, input_B)
                timing_list.append(elapsed)

        # Timings
        # Python
        median_python_time = statistics.median(python_times)
        min_python_time = min(python_times)
        max_python_time = max(python_times)
        print(f"Median Python time: {median_python_time * 1_000_000:.2f} µs")
        print(f"Min Python time: {min_python_time * 1_000_000:.2f} µs")
        print(f"Max Python time: {max_python_time * 1_000_000:.2f} µs")

        # Numpy
        median_numpy_time = statistics.median(numpy_times)
        min_numpy_time = min(numpy_times)
        max_numpy_time = max(numpy_times)
        print()
        print(f"Median NumPy time: {median_numpy_time * 1_000_000:.2f} µs")
        print(f"Min Numpy time: {min_numpy_time * 1_000_000:.2f} µs")
        print(f"Max Numpy time: {max_numpy_time * 1_000_000:.2f} µs")

        # Torch
        median_torch_time = statistics.median(torch_times)
        min_torch_time = min(torch_times)
        max_torch_time = max(torch_times)
        print()
        print(f"Median Torch time: {median_torch_time * 1_000_000:.2f} µs")
        print(f"Min Torch time: {min_torch_time * 1_000_000:.2f} µs")
        print(f"Max Torch time: {max_torch_time * 1_000_000:.2f} µs")

    print("MPS available:", torch.backends.mps.is_available())
    print("MPS built:", torch.backends.mps.is_built())
    A_mps = torch.tensor([1.0, 2.0, 3.0], device="mps")
    print(A_mps.device)
