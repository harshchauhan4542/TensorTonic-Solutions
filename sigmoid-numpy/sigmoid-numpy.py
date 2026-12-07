import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    arr = np.asarray(x, dtype=float)
    out = 1.0/(1.0 + np.exp(-arr))
    if arr.ndim == 0:
        return float(out)

    return out
    pass