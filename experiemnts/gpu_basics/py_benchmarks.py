import numpy as np


def basic_python():
    A = [1, 2, 3]
    B = [4, 5, 6]
    res = [0] * len(A)
    for i, (a, b) in enumerate(zip(A, B)):
        res[i] = a + b
    return res


def basic_numpy():
    A = np.array([1, 2, 3])
    B = np.array([4, 5, 6])
    return A + B


if __name__ == "__main__":
    print(basic_python())
    print(basic_numpy())
