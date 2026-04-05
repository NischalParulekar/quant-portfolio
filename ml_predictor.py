"""
Machine Learning module for stock return prediction.
Uses Random Forest with technical indicators as features.
"""
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_squared_error
from typing import Dict, Tuple, Optional


def create_features(prices: pd.Series, ticker: str) -> pd.DataFrame:
    """
    Create technical indicator features for ML model.

    Args:
        prices: Series of stock prices
        ticker: Ticker symbol

    Returns:
        DataFrame with features
    """
    df = pd.DataFrame({'price': prices})

    # Calculate returns
    df['returns_1d'] = prices.pct_change(1)
    df['returns_5d'] = prices.pct_change(5)
    df['returns_10d'] = prices.pct_change(10)
    df['returns_20d'] = prices.pct_change(20)

    # Moving averages
    df['ma_10'] = prices.rolling(window=10).mean()
    df['ma_20'] = prices.rolling(window=20).mean()
    df['ma_50'] = prices.rolling(window=50).mean()

    # Price relative to moving averages
    df['price_to_ma10'] = prices / df['ma_10']
    df['price_to_ma20'] = prices / df['ma_20']

    # Volatility
    df['volatility_10d'] = df['returns_1d'].rolling(window=10).std()
    df['volatility_20d'] = df['returns_1d'].rolling(window=20).std()

    # Trend indicators
    df['trend_10d'] = (prices - prices.shift(10)) / prices.shift(10)
    df['trend_20d'] = (prices - prices.shift(20)) / prices.shift(20)

    # Momentum
    df['momentum_10d'] = prices.diff(10)
    df['momentum_20d'] = prices.diff(20)

    # Target: next day return
    df['target'] = df['returns_1d'].shift(-1)

    return df.dropna()


def train_predictor(
    prices: pd.Series,
    ticker: str,
    test_size: float = 0.2
) -> Dict:
    """
    Train a Random Forest model to predict next-day returns.

    Args:
        prices: Series of stock prices
        ticker: Stock ticker
        test_size: Fraction of data for testing

    Returns:
        Dictionary with model, predictions, and metrics
    """
    # Create features
    df = create_features(prices, ticker)

    if len(df) < 100:
        return {
            'success': False,
            'message': 'Insufficient data for training (need at least 100 days)'
        }

    # Prepare features and target
    feature_cols = [col for col in df.columns if col not in ['price', 'target']]
    X = df[feature_cols]
    y = df['target']

    # Split data chronologically (no shuffle for time series)
    split_idx = int(len(X) * (1 - test_size))
    X_train, X_test = X.iloc[:split_idx], X.iloc[split_idx:]
    y_train, y_test = y.iloc[:split_idx], y.iloc[split_idx:]

    # Train model
    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=10,
        min_samples_split=5,
        random_state=42,
        n_jobs=-1
    )
    model.fit(X_train, y_train)

    # Make predictions
    y_pred_train = model.predict(X_train)
    y_pred_test = model.predict(X_test)

    # Calculate metrics
    r2_train = r2_score(y_train, y_pred_train)
    r2_test = r2_score(y_test, y_pred_test)
    rmse_train = np.sqrt(mean_squared_error(y_train, y_pred_train))
    rmse_test = np.sqrt(mean_squared_error(y_test, y_pred_test))

    # Feature importance
    importance = pd.DataFrame({
        'feature': feature_cols,
        'importance': model.feature_importances_
    }).sort_values('importance', ascending=False)

    return {
        'success': True,
        'model': model,
        'ticker': ticker,
        'r2_train': r2_train,
        'r2_test': r2_test,
        'rmse_train': rmse_train,
        'rmse_test': rmse_test,
        'predictions': pd.DataFrame({
            'actual': y_test,
            'predicted': y_pred_test,
            'date': y_test.index
        }),
        'feature_importance': importance,
        'train_dates': X_train.index,
        'test_dates': X_test.index
    }


def predict_portfolio_returns(
    prices_df: pd.DataFrame,
    weights: np.ndarray,
    tickers: list
) -> Dict:
    """
    Train models for each stock and predict portfolio returns.

    Args:
        prices_df: DataFrame of prices for all tickers
        weights: Portfolio weights
        tickers: List of ticker symbols

    Returns:
        Dictionary with predictions for each stock
    """
    results = {}

    for i, ticker in enumerate(tickers):
        if ticker not in prices_df.columns:
            continue

        prices = prices_df[ticker].dropna()
        if len(prices) < 100:
            results[ticker] = {'success': False, 'message': 'Insufficient data'}
            continue

        result = train_predictor(prices, ticker)
        results[ticker] = result

    return results


def get_ensemble_prediction(prices_df: pd.DataFrame, tickers: list) -> pd.DataFrame:
    """
    Get average predicted returns across all stocks for allocation hints.

    Args:
        prices_df: DataFrame of prices
        tickers: List of tickers

    Returns:
        DataFrame with predicted returns for each stock
    """
    predictions = {}

    for ticker in tickers:
        if ticker not in prices_df.columns:
            continue

        prices = prices_df[ticker].dropna()
        if len(prices) < 50:
            continue

        try:
            result = train_predictor(prices, ticker, test_size=0.2)
            if result['success']:
                # Get the last prediction (most recent)
                last_pred = result['predictions']['predicted'].iloc[-1]
                predictions[ticker] = {
                    'predicted_return': last_pred,
                    'r2_score': result['r2_test'],
                    'model_quality': 'Good' if result['r2_test'] > 0 else 'Poor'
                }
        except:
            continue

    return pd.DataFrame(predictions).T if predictions else pd.DataFrame()
