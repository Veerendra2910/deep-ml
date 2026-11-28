import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    a1=np.array(a)
    mul=1
    for _ in range(len(new_shape)):
        mul=mul*new_shape[_]
    if a1.size!=mul:
        return []
    else:
        r=a1.reshape(new_shape)
        reshaped_matrix=r.tolist()
        return reshaped_matrix