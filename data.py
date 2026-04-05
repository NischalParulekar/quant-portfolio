"""
Data fetching and preprocessing utilities for the portfolio dashboard.
Includes international market support.
"""
import yfinance as yf
import pandas as pd
import numpy as np
from typing import List, Tuple, Optional, Dict
from market_config import (
    BRICS_COUNTRIES, NATO_COUNTRIES, GLOBAL_INDICES,
    get_countries_by_region, get_country_tickers
)


def fetch_stock_data(
    tickers: List[str],
    start_date: str,
    end_date: str,
    interval: str = "1d"
) -> pd.DataFrame:
    """
    Fetch historical stock price data from Yahoo Finance.

    Args:
        tickers: List of stock ticker symbols
        start_date: Start date in 'YYYY-MM-DD' format
        end_date: End date in 'YYYY-MM-DD' format
        interval: Data interval ('1d', '1wk', '1mo')

    Returns:
        DataFrame with adjusted close prices for each ticker
    """
    data = yf.download(
        tickers=tickers,
        start=start_date,
        end=end_date,
        interval=interval,
        auto_adjust=True,
        progress=False
    )

    # Handle single ticker case
    if len(tickers) == 1:
        return data['Close'].to_frame(tickers[0])

    # Multi-ticker case
    if 'Close' in data.columns:
        return data['Close']
    return data


def calculate_returns(
    prices: pd.DataFrame,
    periods: int = 1,
    log_returns: bool = False
) -> pd.DataFrame:
    """
    Calculate returns from price data.

    Args:
        prices: DataFrame of prices
        periods: Number of periods for return calculation
        log_returns: If True, calculate log returns

    Returns:
        DataFrame of returns
    """
    if log_returns:
        return np.log(prices / prices.shift(periods)).dropna()
    return prices.pct_change(periods).dropna()


def get_stock_info(ticker: str) -> dict:
    """
    Get company information for a ticker.

    Args:
        ticker: Stock ticker symbol

    Returns:
        Dictionary with company info
    """
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        return {
            'name': info.get('longName', ticker),
            'sector': info.get('sector', 'N/A'),
            'market_cap': info.get('marketCap', 0),
            'pe_ratio': info.get('trailingPE', 0),
            'beta': info.get('beta', 1.0)
        }
    except:
        return {'name': ticker, 'sector': 'N/A', 'market_cap': 0, 'pe_ratio': 0, 'beta': 1.0}


def get_sp500_data(start_date: str, end_date: str) -> pd.Series:
    """
    Get S&P 500 data for benchmark comparison.

    Args:
        start_date: Start date
        end_date: End date

    Returns:
        Series of S&P 500 prices
    """
    spy = yf.download('SPY', start=start_date, end=end_date, progress=False)
    return spy['Close']


def calculate_annualized_stats(returns: pd.DataFrame, trading_days: int = 252) -> Tuple[pd.Series, pd.Series]:
    """
    Calculate annualized mean returns and covariance matrix.

    Args:
        returns: DataFrame of returns
        trading_days: Number of trading days in a year

    Returns:
        Tuple of (annualized mean returns, covariance matrix)
    """
    mean_returns = returns.mean() * trading_days
    cov_matrix = returns.cov() * trading_days
    return mean_returns, cov_matrix


def validate_tickers(tickers: List[str]) -> Tuple[List[str], List[str]]:
    """
    Validate tickers and return valid/invalid lists.

    Args:
        tickers: List of ticker symbols to validate

    Returns:
        Tuple of (valid tickers, invalid tickers)
    """
    valid = []
    invalid = []

    for ticker in tickers:
        try:
            stock = yf.Ticker(ticker)
            hist = stock.history(period="1d")
            if not hist.empty:
                valid.append(ticker.upper())
            else:
                invalid.append(ticker.upper())
        except:
            invalid.append(ticker.upper())

    return valid, invalid


# ==================== INTERNATIONAL MARKETS ====================

def fetch_indices_by_region(
    region: str,
    start_date: str,
    end_date: str
) -> pd.DataFrame:
    """
    Fetch major indices for a specific region.

    Args:
        region: 'BRICS', 'NATO', 'USA', or 'All'
        start_date: Start date
        end_date: End date

    Returns:
        DataFrame with index prices for each country
    """
    countries = get_countries_by_region(region)
    indices = {}

    for country in countries:
        country_data = None
        if country in BRICS_COUNTRIES:
            country_data = BRICS_COUNTRIES[country]
        elif country in NATO_COUNTRIES:
            country_data = NATO_COUNTRIES[country]

        if country_data and country_data.get('index'):
            indices[country] = country_data['index']

    if not indices:
        return pd.DataFrame()

    # Fetch all indices
    index_tickers = list(indices.values())
    data = fetch_stock_data(index_tickers, start_date, end_date)

    # Rename columns to country names
    country_map = {v: k for k, v in indices.items()}
    if isinstance(data, pd.DataFrame):
        data = data.rename(columns=country_map)

    return data


def fetch_country_assets(
    country: str,
    start_date: str,
    end_date: str,
    asset_type: str = "mixed"
) -> pd.DataFrame:
    """
    Fetch assets for a specific country.

    Args:
        country: Country name
        start_date: Start date
        end_date: End date
        asset_type: 'indices', 'stocks', 'etfs', or 'mixed'

    Returns:
        DataFrame with asset prices
    """
    tickers = get_country_tickers(country, asset_type)

    if not tickers:
        return pd.DataFrame()

    return fetch_stock_data(tickers, start_date, end_date)


def fetch_global_indices(
    start_date: str,
    end_date: str,
    category: str = None
) -> pd.DataFrame:
    """
    Fetch global market indices.

    Args:
        start_date: Start date
        end_date: End date
        category: Filter by category ('Americas', 'Europe', 'Asia Pacific', 'Emerging')

    Returns:
        DataFrame with index prices
    """
    indices = {}

    if category and category in GLOBAL_INDICES:
        indices = GLOBAL_INDICES[category]
    else:
        for cat_indices in GLOBAL_INDICES.values():
            indices.update(cat_indices)

    if not indices:
        return pd.DataFrame()

    tickers = list(indices.values())
    data = fetch_stock_data(tickers, start_date, end_date)

    # Rename with descriptive names
    name_map = {v: k for k, v in indices.items()}
    if isinstance(data, pd.DataFrame):
        data = data.rename(columns=name_map)

    return data


def get_available_countries(region: str = None) -> List[str]:
    """
    Get list of available countries.

    Args:
        region: Optional filter by 'BRICS', 'NATO', 'USA', or 'All'

    Returns:
        List of country names
    """
    return get_countries_by_region(region) if region else (
        list(BRICS_COUNTRIES.keys()) + list(NATO_COUNTRIES.keys())
    )


def get_country_index(country: str) -> str:
    """
    Get the main index ticker for a country.

    Args:
        country: Country name

    Returns:
        Index ticker symbol or None
    """
    if country in BRICS_COUNTRIES:
        return BRICS_COUNTRIES[country].get('index')
    elif country in NATO_COUNTRIES:
        return NATO_COUNTRIES[country].get('index')
    return None


def fetch_multi_country_data(
    countries: List[str],
    start_date: str,
    end_date: str,
    use_indices: bool = True
) -> Dict[str, pd.DataFrame]:
    """
    Fetch data for multiple countries.

    Args:
        countries: List of country names
        start_date: Start date
        end_date: End date
        use_indices: If True, fetch indices; if False, fetch stocks

    Returns:
        Dictionary mapping country names to DataFrames
    """
    results = {}

    for country in countries:
        asset_type = "indices" if use_indices else "stocks"
        data = fetch_country_assets(country, start_date, end_date, asset_type)

        if not data.empty:
            results[country] = data

    return results
