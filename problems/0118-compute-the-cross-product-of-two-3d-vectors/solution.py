import numpy as np

def cross_product(a, b):
    # Your code here
    a1=np.array(a)
    b1=np.array(b)
    result=np.cross(a1,b1)
    
    return result.tolist()