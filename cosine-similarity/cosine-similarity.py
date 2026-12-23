import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    
    numr = np.dot(a,b)
    deno = np.linalg.norm(a) * np.linalg.norm(b);

    if(numr == 0): 
        return 0

    return numr/deno