import numpy as np
import pandas as pd

def portfolio_return(returns):
    return np.prod(1 + np.array(returns)) - 1

def benchmark_return(returns):
    return np.prod(1 + np.array(returns)) - 1

def value_add(portfolio_returns, benchmark_returns):
    return portfolio_return(portfolio_returns) - benchmark_return(benchmark_returns)

def volatility(returns):
    return np.std(returns, ddof=1) * np.sqrt(252)

def sharpe_ratio(returns, risk_free_rate=0.0):
    mean_return = np.mean(returns)
    vol = np.std(returns, ddof=1) * np.sqrt(252)
    annualized_return = (1 + mean_return) ** 252 - 1
    rf_annual = (1 + risk_free_rate) ** 252 - 1
    return (annualized_return - rf_annual) / vol if vol > 0 else None

def tracking_error(portfolio_returns, benchmark_returns):
    diff = np.array(portfolio_returns) - np.array(benchmark_returns)
    return np.std(diff - np.mean(diff), ddof=1) * np.sqrt(252)

def information_ratio(portfolio_returns, benchmark_returns):
    va = value_add(portfolio_returns, benchmark_returns)
    te = tracking_error(portfolio_returns, benchmark_returns)
    return va / te if te > 0 else None
