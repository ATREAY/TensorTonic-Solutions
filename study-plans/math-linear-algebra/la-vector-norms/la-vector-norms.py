import numpy as np

def vector_norms(v: list) -> np.ndarray:
    """
    Returns a float64 array containing the L1, L2, and infinity norms.
    """
    v = np.asarray(v, dtype=np.float64)
    l1 = np.sum(np.abs(v))
    l2 = np.sqrt(np.sum(v**2))
    lf = np.max(np.abs(v))
    res = np.asarray([l1, l2, lf],dtype=np.float64)
    return res