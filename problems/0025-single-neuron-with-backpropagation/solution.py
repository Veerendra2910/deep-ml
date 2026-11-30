import numpy as np
def train_neuron(features: np.ndarray, labels: np.ndarray, initial_weights: np.ndarray, initial_bias: float, learning_rate: float, epochs: int) -> (np.ndarray, float, list[float]):
    # Your code here
    mse_values=[]
    m=len(labels)
    for epoch in range(epochs):
        z=np.dot(features,initial_weights)+initial_bias
        predictions = 1 / (1 + np.exp(-z))
        mse=np.mean((predictions-labels)**2)
        mse_values.append(mse)
        delta = (predictions - labels) * predictions * (1 - predictions)
        dw = (2 / m) * np.dot(features.T, delta)
        db = (2 / m) * np.sum(delta)
        updated_weights = initial_weights - learning_rate * dw
        updated_bias = initial_bias- learning_rate * db
        initial_weights=updated_weights
        initial_bias=updated_bias

    return updated_weights, updated_bias, mse_values