import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    x = np.asarray(X, dtype=float)
    mu = np.mean(x, axis=0)
    xc = x - mu
    c = (xc.T @ xc) / (len(x) - 1)
    
    return c