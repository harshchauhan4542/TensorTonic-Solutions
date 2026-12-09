import math

def pmf_at(n, p, i):
    return math.comb(n, i)*(p**i)*((1-p)**(n-i))

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    pmf = pmf_at(n, p, k)
    cdf = sum(pmf_at(n, p, i) for i in range(k+1))

    return {
        "pmf": float(pmf),
        "cdf": float(cdf)
    }