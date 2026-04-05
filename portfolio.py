"""
Modern Portfolio Theory optimization using mean-variance optimization.
"""
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from typing import Tuple, Dict, Optional


def portfolio_performance(
    weights: np.ndarray,
    mean_returns: pd.Series,
    cov_matrix: pd.DataFrame
) -> Tuple[float, float]:
    """
    Calculate expected return and volatility of a portfolio.

    Args:
        weights: Portfolio weights
        mean_returns: Expected returns for each asset
        cov_matrix: Covariance matrix of returns

    Returns:
        Tuple of (expected return, volatility)
    """
    portfolio_return = np.sum(mean_returns * weights)
    portfolio_volatility = np.sqrt(np.dot(weights.T, np.dot(cov_matrix, weights)))
    return portfolio_return, portfolio_volatility


def sharpe_ratio(
    weights: np.ndarray,
    mean_returns: pd.Series,
    cov_matrix: pd.DataFrame,
    risk_free_rate: float = 0.02
) -> float:
    """
    Calculate negative Sharpe ratio (for minimization).

    Args:
        weights: Portfolio weights
        mean_returns: Expected returns
        cov_matrix: Covariance matrix
        risk_free_rate: Annual risk-free rate

    Returns:
        Negative Sharpe ratio
    """
    p_return, p_volatility = portfolio_performance(weights, mean_returns, cov_matrix)
    return -(p_return - risk_free_rate) / p_volatility


def optimize_sharpe_ratio(
    mean_returns: pd.Series,
    cov_matrix: pd.DataFrame,
    risk_free_rate: float = 0.02,
    constraints: Optional[Dict] = None
) -> Dict:
    """
    Optimize portfolio for maximum Sharpe ratio.

    Args:
        mean_returns: Expected returns for each asset
        cov_matrix: Covariance matrix
        risk_free_rate: Risk-free rate
        constraints: Additional constraints dict

    Returns:
        Dictionary with optimization results
    """
    num_assets = len(mean_returns)
    args = (mean_returns, cov_matrix, risk_free_rate)

    # Constraints: weights sum to 1, weights between 0 and 1 (long-only)
    constraints_list = [
        {'type': 'eq', 'fun': lambda x: np.sum(x) - 1}  # Sum to 1
    ]
    if constraints:
        constraints_list.append(constraints)

    bounds = tuple((0, 1) for _ in range(num_assets))

    # Initial guess: equal weights
    x0 = np.array([1/num_assets] * num_assets)

    result = minimize(
        sharpe_ratio,
        x0,
        args=args,
        method='SLSQP',
        bounds=bounds,
        constraints=constraints_list
    )

    if result.success:
        weights = result.x
        ret, vol = portfolio_performance(weights, mean_returns, cov_matrix)
        sharpe = (ret - risk_free_rate) / vol

        return {
            'success': True,
            'weights': weights,
            'expected_return': ret,
            'volatility': vol,
            'sharpe_ratio': sharpe
        }
    else:
        return {'success': False, 'message': result.message}


def minimize_volatility(
    mean_returns: pd.Series,
    cov_matrix: pd.DataFrame,
    target_return: Optional[float] = None
) -> Dict:
    """
    Find the portfolio with minimum volatility.

    Args:
        mean_returns: Expected returns
        cov_matrix: Covariance matrix
        target_return: Optional target return constraint

    Returns:
        Dictionary with optimization results
    """
    num_assets = len(mean_returns)
    args = (mean_returns, cov_matrix)

    constraints = [{'type': 'eq', 'fun': lambda x: np.sum(x) - 1}]

    if target_return is not None:
        constraints.append({
            'type': 'eq',
            'fun': lambda x: np.sum(mean_returns * x) - target_return
        })

    bounds = tuple((0, 1) for _ in range(num_assets))
    x0 = np.array([1/num_assets] * num_assets)

    result = minimize(
        lambda weights, mr, cov: portfolio_performance(weights, mr, cov)[1],
        x0,
        args=args,
        method='SLSQP',
        bounds=bounds,
        constraints=constraints
    )

    if result.success:
        weights = result.x
        ret, vol = portfolio_performance(weights, mean_returns, cov_matrix)

        return {
            'success': True,
            'weights': weights,
            'expected_return': ret,
            'volatility': vol
        }
    else:
        return {'success': False, 'message': result.message}


def generate_efficient_frontier(
    mean_returns: pd.Series,
    cov_matrix: pd.DataFrame,
    num_portfolios: int = 100,
    risk_free_rate: float = 0.02
) -> pd.DataFrame:
    """
    Generate portfolios along the efficient frontier.

    Args:
        mean_returns: Expected returns
        cov_matrix: Covariance matrix
        num_portfolios: Number of portfolios to generate
        risk_free_rate: Risk-free rate

    Returns:
        DataFrame with portfolio statistics
    """
    results = {
        'return': [],
        'volatility': [],
        'sharpe': []
    }

    # Add ticker columns dynamically
    tickers = mean_returns.index.tolist()
    for ticker in tickers:
        results[f'weight_{ticker}'] = []

    # Find min and max return bounds
    min_return = mean_returns.min()
    max_return = mean_returns.max()

    target_returns = np.linspace(min_return, max_return, num_portfolios)

    for target in target_returns:
        result = minimize_volatility(mean_returns, cov_matrix, target)
        if result['success']:
            ret = result['expected_return']
            vol = result['volatility']
            sharpe_val = (ret - risk_free_rate) / vol if vol > 0 else 0

            results['return'].append(ret)
            results['volatility'].append(vol)
            results['sharpe'].append(sharpe_val)

            for i, ticker in enumerate(tickers):
                results[f'weight_{ticker}'].append(result['weights'][i])

    return pd.DataFrame(results)


def generate_random_portfolios(
    mean_returns: pd.Series,
    cov_matrix: pd.DataFrame,
    num_portfolios: int = 5000,
    risk_free_rate: float = 0.02
) -> pd.DataFrame:
    """
    Generate random portfolios for visualization.

    Args:
        mean_returns: Expected returns
        cov_matrix: Covariance matrix
        num_portfolios: Number of random portfolios
        risk_free_rate: Risk-free rate

    Returns:
        DataFrame with random portfolio results
    """
    num_assets = len(mean_returns)
    results = {
        'return': [],
        'volatility': [],
        'sharpe': []
    }

    tickers = mean_returns.index.tolist()
    for ticker in tickers:
        results[f'weight_{ticker}'] = []

    np.random.seed(42)

    for _ in range(num_portfolios):
        # Generate random weights that sum to 1
        weights = np.random.random(num_assets)
        weights /= np.sum(weights)

        ret, vol = portfolio_performance(weights, mean_returns, cov_matrix)
        sharpe_val = (ret - risk_free_rate) / vol if vol > 0 else 0

        results['return'].append(ret)
        results['volatility'].append(vol)
        results['sharpe'].append(sharpe_val)

        for i, ticker in enumerate(tickers):
            results[f'weight_{ticker}'].append(weights[i])

    return pd.DataFrame(results)
