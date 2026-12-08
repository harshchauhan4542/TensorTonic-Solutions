import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    x = np.asarray(x, dtype=float)
    n = len(x)
    x_mean = float(x.mean())

    s2 = 0.0
    for i in range(n):
        s2 += (x[i]-x_mean)**2

    s2 /= (n-1)
        
    s = np.sqrt(s2)

    return {"variance": float(s2), "standard_deviation": float(s)}
    