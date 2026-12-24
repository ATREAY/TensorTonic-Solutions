import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    A = np.asarray(A)
    n, m = A.shape
    sum=0
    for i in range(n):
        for j in range(m):
            if i == j:
                sum += A[i,j]
    return sum