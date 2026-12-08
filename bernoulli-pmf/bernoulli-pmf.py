import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    x = np.asarray(x, dtype=float)
    # y = np.zeros(len(x))

    # for i in range(len(x)):
    #     if x[i]==0:
    #         y[i] = 1 - p
    #     else:
    #         y[i] = p

    y = np.where(x==1, p, 1 - p)

    return {
        "pmf": y,
        "mean": p,
        "variance": p*(1-p)
    }