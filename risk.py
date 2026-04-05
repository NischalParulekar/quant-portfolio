"""
Risk metrics calculation module.
Implements various risk measures used in quantitative finance.
"""
import numpy as np
import pandas as pd
from typing import Tuple, Dict
from scipy import stats


def calculate_var(
    returns: pd.Series,
    confidence: float = 0.95,
    method: str = 'historical'
) -> float:
    """
    Calculate Value at Risk (VaR).

    Args:
        returns: Series of returns
        confidence: Confidence level (e.g., 0.95 for 95%)
        method: 'historical' or 'parametric'

    Returns:
        VaR as a decimal (e.g., 0.02 means 2% loss)
    """
    if method == 'historical':
        # Historical VaR: percentile of past returns
        return -np.percentile(returns.dropna(), (1 - confidence) * 100)
    else:
        # Parametric VaR: assumes normal distribution
        mean = returns.mean()
        std = returns.std()
        z_score = stats.norm.ppf(1 - confidence)
        return -(mean + z_score * std)


def calculate_cvar(
    returns: pd.Series,
    confidence: float = 0.95
) -> float:
    """
    Calculate Conditional Value at Risk (CVaR) / Expected Shortfall.

    Args:
        returns: Series of returns
        confidence: Confidence level

    Returns:
        CVaR as a decimal
    """
    var = calculate_var(returns, confidence, 'historical')
    return -returns[returns <= -var].mean()


def calculate_max_drawdown(prices: pd.Series) -> Tuple[float, pd.Series]:
    """
    Calculate maximum drawdown and drawdown series.

    Args:
        prices: Series of prices

    Returns:
        Tuple of (max_drawdown, drawdown_series)
    """
    # Calculate cumulative maximum
    cummax = prices.cummax()
    # Calculate drawdown
    drawdown = (prices - cummax) / cummax
    # Max drawdown is the minimum (most negative)
    max_dd = drawdown.min()

    return max_dd, drawdown


def calculate_sharpe_ratio(
    returns: pd.Series,
    risk_free_rate: float = 0.02,
    trading_days: int = 252
) -> float:
    """
    Calculate annualized Sharpe ratio.

    Args:
        returns: Series of returns
        risk_free_rate: Annual risk-free rate
        trading_days: Number of trading days per year

    Returns:
        Annualized Sharpe ratio
    """
    excess_returns = returns.mean() * trading_days - risk_free_rate
    volatility = returns.std() * np.sqrt(trading_days)
    return excess_returns / volatility if volatility > 0 else 0


def calculate_sortino_ratio(
    returns: pd.Series,
    risk_free_rate: float = 0.02,
    trading_days: int = 252
) -> float:
    """
    Calculate Sortino ratio (uses downside deviation only).

    Args:
        returns: Series of returns
        risk_free_rate: Annual risk-free rate
        trading_days: Number of trading days

    Returns:
        Annualized Sortino ratio
    """
    excess_returns = returns.mean() * trading_days - risk_free_rate
    # Downside deviation (only negative returns)
    downside_returns = returns[returns < 0]
    downside_vol = downside_returns.std() * np.sqrt(trading_days) if len(downside_returns) > 0 else 0
    return excess_returns / downside_vol if downside_vol > 0 else float('inf')


def calculate_beta(
    stock_returns: pd.Series,
    market_returns: pd.Series
) -> float:
    """
    Calculate beta (systematic risk) relative to market.

    Args:
        stock_returns: Stock returns series
        market_returns: Market returns series

    Returns:
        Beta value
    """
    # Align indices - join on common dates
    df = pd.DataFrame({'stock': stock_returns, 'market': market_returns}).dropna()

    if len(df) < 30:
        return 1.0  # Default to market beta if insufficient data

    # Extract aligned 1D arrays
    stock_vals = df['stock'].values
    market_vals = df['market'].values

    # Calculate covariance and variance using numpy
    covariance = np.cov(stock_vals, market_vals)[0, 1]
    market_variance = np.var(market_vals)

    return covariance / market_variance if market_variance > 0 else 1.0


def calculate_calmar_ratio(
    returns: pd.Series,
    prices: pd.Series,
    trading_days: int = 252
) -> float:
    """
    Calculate Calmar ratio (return / max drawdown).

    Args:
        returns: Series of returns
        prices: Series of prices
        trading_days: Number of trading days

    Returns:
        Calmar ratio
    """
    annual_return = returns.mean() * trading_days
    max_dd = abs(calculate_max_drawdown(prices)[0])
    return annual_return / max_dd if max_dd > 0 else 0


def calculate_all_metrics(
    prices: pd.Series,
    market_prices: pd.Series = None,
    confidence: float = 0.95
) -> Dict:
    """
    Calculate all risk metrics for a single asset.

    Args:
        prices: Series of prices
        market_prices: Market benchmark prices (optional)
        confidence: VaR confidence level

    Returns:
        Dictionary of all metrics
    """
    returns = prices.pct_change().dropna()

    if len(returns) < 30:
        return {'error': 'Insufficient data'}

    metrics = {
        'total_return': (prices.iloc[-1] / prices.iloc[0] - 1) * 100,
        'annualized_return': returns.mean() * 252 * 100,
        'annualized_volatility': returns.std() * np.sqrt(252) * 100,
        'sharpe_ratio': calculate_sharpe_ratio(returns),
        'sortino_ratio': calculate_sortino_ratio(returns),
        'var_95': calculate_var(returns, 0.95) * 100,
        'cvar_95': calculate_cvar(returns, 0.95) * 100,
        'max_drawdown': calculate_max_drawdown(prices)[0] * 100,
        'skewness': returns.skew(),
        'kurtosis': returns.kurtosis(),
    }

    if market_prices is not None and not market_prices.empty:
        try:
            market_returns = market_prices.pct_change().dropna()
            if len(market_returns) > 0:
                metrics['beta'] = calculate_beta(returns, market_returns)
                metrics['calmar_ratio'] = calculate_calmar_ratio(returns, prices)
        except:
            # If beta calculation fails, skip it
            pass

    return metrics


def calculate_portfolio_risk_metrics(
    prices_df: pd.DataFrame,
    weights: np.ndarray,
    tickers: list,
    market_prices: pd.Series = None
) -> Dict:
    """
    Calculate risk metrics for a portfolio.

    Args:
        prices_df: DataFrame of prices
        weights: Portfolio weights
        tickers: List of tickers
        market_prices: Market benchmark prices

    Returns:
        Dictionary of portfolio metrics
    """
    # Calculate portfolio prices (weighted combination)
    portfolio_prices = (prices_df[tickers] * weights).sum(axis=1)

    return calculate_all_metrics(portfolio_prices, market_prices)


def get_risk_level(volatility: float) -> str:
    """
    Categorize risk level based on annualized volatility.

    Args:
        volatility: Annualized volatility percentage

    Returns:
        Risk level string
    """
    if volatility < 15:
        return 'Low'
    elif volatility < 25:
        return 'Medium'
    elif volatility < 35:
        return 'High'
    else:
        return 'Very High'
