import numpy as np

def compute_chain_rule_gradient(functions: list[str], x: float) -> float:
    """
    Compute derivative of composite functions using chain rule.
    
    Args:
        functions: List of function names (applied right to left)
                  Available: 'square', 'sin', 'exp', 'log'
        x: Point at which to evaluate derivative
    
    Returns:
        Derivative value at x
    
    Example:
        ['sin', 'square'] represents sin(x²)
        ['exp', 'sin', 'square'] represents exp(sin(x²))
    """
    # Your code here
    result = 1.0

    for i in reversed(functions):
        if i == 'square':
            result *= 2 * x
            x = x ** 2

        elif i == 'sin':
            result *= np.cos(x)
            x = np.sin(x)

        elif i == 'exp':
            result *= np.exp(x)
            x = np.exp(x)

        elif i == 'log':
            result *= 1 / x
            x = np.log(x)

    return result
    
        
    
