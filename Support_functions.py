import numpy as np

import numpy as np

def compute_annual_vol(weights, Sigma, c):
    """
    Annualized portfolio volatility.
    weights: (N,) vector
    Sigma: (N,N) covariance matrix
    c: scaling factor (e.g. 12 for monthly to annual)
    """
    weights = np.asarray(weights)
    Sigma = np.asarray(Sigma)
    vol = np.sqrt(weights @ Sigma @ weights) * np.sqrt(c)
    return vol


def compute_annual_SR(weights, mu, Sigma, c):
    """
    Annualized Sharpe ratio.
    weights: (N,) vector
    mu: (N,) mean returns vector
    Sigma: (N,N) covariance matrix
    c: scaling factor
    """
    weights = np.asarray(weights)
    mu = np.asarray(mu)
    Sigma = np.asarray(Sigma)

    numerator = weights @ mu
    denominator = np.sqrt(weights @ Sigma @ weights)
    SR = numerator / denominator * np.sqrt(c)
    return SR

