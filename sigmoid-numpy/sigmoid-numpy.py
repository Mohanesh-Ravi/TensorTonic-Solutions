import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """
    sigma  = np.power((1+np.exp(-np.array(x,dtype=float))),-1)
    return sigma
    # Write code here
    
    