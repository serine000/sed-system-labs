import time

import numpy as np


def basic_python(A, B):
    res = [0] * len(A)
    for i, (a, b) in enumerate(zip(A, B)):
        res[i] = a + b
    return res


def basic_numpy(A, B):
    return A + B


if __name__ == "__main__":

    N = 1000

    A = list(range(1, N + 1))
    B = list(range(1, N + 1))

    A_np = np.array(A)
    B_np = np.array(B)

    start = time.perf_counter()
    result_python = basic_python(A, B)
    elapsed_python = time.perf_counter() - start
    print(f"{elapsed_python:.3f}")

    start = time.perf_counter()
    result_numpy = basic_numpy(A_np, B_np)
    elapsed_numpy = time.perf_counter() - start
    print(f"{elapsed_numpy:.3f}")

    print(np.array_equal(result_python, result_numpy))
