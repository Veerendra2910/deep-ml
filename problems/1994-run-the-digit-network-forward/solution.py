import numpy as np

def digit_network_forward(image, weights, biases):

    x = np.array(image).flatten()

    for i in range(len(weights)):
        w = np.array(weights[i])
        b = np.array(biases[i])

        z = w @ x + b
        x = 1 / (1 + np.exp(-z))

    output = np.round(x, 4).tolist()
    predicted_digit = int(np.argmax(x))

    return output, predicted_digit