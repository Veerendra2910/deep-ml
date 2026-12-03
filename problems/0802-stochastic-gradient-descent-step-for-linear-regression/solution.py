import numpy as np

def sgd_update(X: np.ndarray, y: np.ndarray, weights: np.ndarray, learning_rate: float, n_iter: int) -> list:
    """
    Perform n_iter steps of stochastic gradient descent on a linear regression
    model with MSE loss, cycling through samples in order.

    Returns the final weight vector as a Python list.
    """
    
    while n_iter>0:
        if n_iter==0:
            return weights
        for i in range(len(y)):
            Y=np.dot(X[i],weights)
            error=Y-y[i]
            
            grad=2*(Y-y[i])*X[i]
            weights=weights-learning_rate*grad
            n_iter-=1
            if n_iter==0:
               return weights.tolist()
            

            
                
    return weights.tolist()
