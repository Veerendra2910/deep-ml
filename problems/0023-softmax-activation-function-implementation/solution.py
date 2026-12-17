import math

def softmax(scores: list[float]) -> list[float]:
    # Your code here
    result=[]
    n=0
    m=max(scores)
    for i in range(len(scores)):
        n+=math.exp(scores[i]-m)
    for score in scores:
        result.append(math.exp(score-m)/n)
    return result