import math

def poisson_pmf_cdf(lam: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    p0 = math.exp(-lam)
    cdf = p0
    pmf = p0

    for i in range(1, k + 1):
        pmf = pmf * lam / i
        cdf += pmf

    return {
        "pmf" : float(pmf),
        "cdf": float(cdf)
    }