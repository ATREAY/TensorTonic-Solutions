import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    def norm(values):
        tot = 0.0
        for val in values:
            if norm_type == "l1":
                tot += abs(val)
            elif norm_type == "l2":
                tot += val * val
            elif abs(val) > tot:
                tot = abs(val)
        if norm_type == "l2":
            return math.sqrt(tot)
        return tot

    rows, cols = len(matrix), len(matrix[0])
    if axis == 0:
        col_norm = [norm([row[j] for row in matrix]) for j in range(cols)]
        norms = [col_norm for row in matrix]
    elif axis == 1:
        norms = [[norm(row)] * cols for row in matrix]
    else:
        whole = norm([val for row in matrix for val in row])
        norms = [[whole] * cols for row in matrix]

    result = [[0.0] * cols for row in matrix]
    for i in range(rows):
        for j  in range(cols):
            if norms[i][j] != 0:
                result[i][j] = matrix[i][j]/norms[i][j]
    return np.array(result)
    