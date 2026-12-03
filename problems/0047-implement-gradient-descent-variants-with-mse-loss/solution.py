import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    """
    Perform gradient descent optimization.
    
    Args:
        X: Feature matrix of shape (m, n)
        y: Target values of shape (m,)
        weights: Initial weights of shape (n,)
        learning_rate: Step size for gradient descent
        n_epochs: Number of complete passes through the dataset
        batch_size: Size of batches for mini-batch gradient descent (default: 1)
        method: Type of gradient descent ('batch', 'stochastic', or 'mini_batch')
    
    Returns:
        Optimized weights
    """
    # Your code here
    if method=='batch':
        for _ in range(n_epochs):
            Y=np.dot(X,weights)
            weights=weights-learning_rate*(2*np.dot((X.T),(Y-y))/len(y))
        return weights
    
    elif method=='stochastic':
        while n_epochs>0:
            for i in range(len(y)):
                Y=np.dot(X[i],weights)
                weights=weights-learning_rate*(2*np.dot((X[i].T),(Y-y[i])))
            n_epochs-=1
        return weights
    elif method=='mini_batch':
        m=len(y)
        for _ in range(n_epochs):
            for start in range(0, m, batch_size):
                end = start + batch_size

                X_batch = X[start:end]
                y_batch = y[start:end]

                Y = np.dot(X_batch, weights)

                grad = 2 * np.dot(
                    X_batch.T, Y - y_batch
                ) / len(y_batch)

                weights = weights - learning_rate * grad

    return weights

