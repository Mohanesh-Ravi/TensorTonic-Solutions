import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """
    X = np.array(x, dtype = float)
    negate = -1.*(X)
    sigma = np.power(1+np.exp(negate),-1)

    return sigma
    # Write code here
    
    