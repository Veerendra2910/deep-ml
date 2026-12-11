import numpy as np

def diag(A: np.ndarray) -> np.ndarray:
    """Return the main diagonal of square matrix A."""
    # Your code here
    result=[]
    for i in range(A.shape[0]):
        result.append(A[i, i])
    return np.array(result)
