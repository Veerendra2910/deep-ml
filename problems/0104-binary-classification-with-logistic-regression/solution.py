import numpy as np

def predict_logistic(X: np.ndarray, weights: np.ndarray, bias: float) -> np.ndarray:
    """
    Implements binary classification prediction using Logistic Regression.

    Args:
        X: Input feature matrix (shape: N x D)
        weights: Model weights (shape: D)
        bias: Model bias

    Returns:
        Binary predictions (0 or 1)
    """
    # Your code here
    result=[]
    for i in range(len(X)):
        z=np.dot(X[i],weights)+bias
        g=1/(1+np.exp(-z))
        if g>=0.5:
            result.append(1)
        else:
            result.append(0)
    return result
