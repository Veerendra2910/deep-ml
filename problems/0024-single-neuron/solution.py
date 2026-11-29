import math

def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
     #Your code here
    probabilities=[]
    for _ in range(len(features)):
        neuron=0
        for i in range(len(features[_])):
            neuron=neuron+features[_][i]*weights[i]
        neuron=neuron+bias
        probabilities.append(1/(1+math.exp(-neuron)))
    mse=0
    for i in range(len(labels)):
        mse=((labels[i]-probabilities[i])**2)+mse
    mse=mse/len(labels)




        

    return probabilities, mse