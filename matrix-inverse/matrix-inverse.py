import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Returns the inverse as a NumPy array, or None.
    """
    mat = np.asarray(A, dtype=float)
    s = mat.shape[0]
    aug = np.concatenate((mat.copy(), np.eye(s)), axis=1)

    for col in range(s):
        p = col + np.argmax(np.abs(aug[col:, col]))
        if abs(aug[p, col]) < 1e-12:
            return None
        aug[[col, p]] = aug[[p, col]]
        aug[col] /= aug[col, col]

        for row in range(s):
            if row != col:
                aug[row] -= aug[row, col] * aug[col]
    return aug[:, s:]
        

    