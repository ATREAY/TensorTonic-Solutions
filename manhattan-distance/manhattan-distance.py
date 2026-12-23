import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    """
    Returns the Manhattan distance as a Python float.
    """
    diff = np.asarray(x,dtype=float) - np.asarray(y,dtype=float)
    return np.sum(np.abs(diff))