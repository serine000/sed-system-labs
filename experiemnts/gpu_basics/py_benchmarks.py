import random
import statistics
import time

import numpy as np
import torch

WARMUP = 10
REPERITIONS = 30
SIZES = [100, 10_000, 1_000_000]
methods = ["python", "numpy", "torch", "torch_mps"]


def basic_python_addition(A, B):
    res = [0] * len(A)
    for i, (a, b) in enumerate(zip(A, B)):
        res[i] = a + b
    return res


def basic_numpy_addition(A, B):
    return A + B


def basic_tensor_addition(A, B):
    return A + B


def execute(operation, a, b, device):
    if device == "mps":
        torch.mps.synchronize()
        start = time.perf_counter()
        _ = operation(a, b)
        torch.mps.synchronize()
        elapsed = time.perf_counter() - start
        return elapsed
    else:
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

        A_mps = A_t.to("mps")
        B_mps = B_t.to("mps")

        print("---Initial measuremenets---")
        print("PyTorch CPU device:", A_t.device)
        print("PyTorch MPS device:", A_mps.device)
        print(A_t.dtype)
        print(A_t.shape)
        print()

        python_times = []
        numpy_times = []
        torch_times = []
        torch_mps_times = []

        benchmarks = {
            "python": (basic_python_addition, A, B, python_times, ""),
            "numpy": (basic_numpy_addition, A_np, B_np, numpy_times, ""),
            "torch": (basic_tensor_addition, A_t, B_t, torch_times, ""),
            "torch_mps": (basic_tensor_addition, A_mps, B_mps, torch_mps_times, "mps"),
        }

        # Verify correctness
        result_python = basic_python_addition(A, B)
        result_numpy = basic_numpy_addition(A_np, B_np)
        results_torch = basic_tensor_addition(A_t, B_t)
        results_torch_mps = basic_tensor_addition(A_mps, B_mps)

        assert np.array_equal(result_python, result_numpy), "Results don't match!"
        assert np.array_equal(
            results_torch.numpy(), result_numpy
        ), "Results don't match!"
        assert np.array_equal(
            results_torch_mps.cpu().numpy(), result_numpy
        ), "Results don't match!"

        # Warmup
        for rep in range(WARMUP):
            result_python = basic_python_addition(A, B)
            result_numpy = basic_numpy_addition(A_np, B_np)
            result_torch = basic_tensor_addition(A_t, B_t)
            result_torch_mps = basic_tensor_addition(A_mps, B_mps)

        print("Warmup complete.")
        print()

        # Repeated measurements
        for rep in range(REPERITIONS):
            random.shuffle(methods)

            for method in methods:
                fct, input_A, input_B, timing_list, device = benchmarks[method]
                elapsed = execute(fct, input_A, input_B, device)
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

        # Torch MPS
        median_torch_time_mps = statistics.median(torch_mps_times)
        min_torch_time_mps = min(torch_mps_times)
        max_torch_time_mps = max(torch_mps_times)
        print()
        print(f"Median PyTorch MPS time: {median_torch_time_mps * 1_000_000:.2f} µs")
        print(f"Min PyTorch MPS time: {min_torch_time_mps * 1_000_000:.2f} µs")
        print(f"Max PyTorch MPS time: {max_torch_time_mps * 1_000_000:.2f} µs")
