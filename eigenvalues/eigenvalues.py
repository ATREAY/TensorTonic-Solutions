import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    """
    Returns a sorted NumPy array of real eigenvalues.
    """
    m = np.asarray(matrix)
    ev = np.linalg.eigvals(m)
    evR = np.sort(np.real(ev))
    return evR