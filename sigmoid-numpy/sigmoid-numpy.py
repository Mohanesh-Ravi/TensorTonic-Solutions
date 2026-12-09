import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """
    X = np.array(x, dtype = float)

    return (1+(np.exp(-X)))**(-1)
    # Write code here
    
    