import numpy as np

def standard_deviation(returns):
    """
    Compute the standard deviation (volatility) of a set of returns.

    Formula:
        σ = sqrt( Σ (Ri - mean(R))² / n )

    Parameters
    ----------
    returns : array-like
        A list or NumPy array of returns (e.g., [0.01, -0.005, 0.012, 0.007])

    Returns
    -------
    float
        The standard deviation of the given returns.
    """
    # Convert to numpy array and remove NaN values
    returns = np.array(returns, dtype=float)
    returns = returns[~np.isnan(returns)]

    if len(returns) == 0:
        return np.nan

    mean_return = np.mean(returns)
    variance = np.sum((returns - mean_return) ** 2) / len(returns)
    std_dev = np.sqrt(variance)
    return std_dev
