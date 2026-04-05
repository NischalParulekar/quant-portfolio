# 📈 ML-Powered Portfolio Optimizer

A professional-grade portfolio optimization dashboard combining **Modern Portfolio Theory** with **Machine Learning** for smarter investment decisions. Now with **International Markets Support** - covering BRICS countries, NATO nations, and global markets!

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3+-orange.svg)
![International](https://img.shields.io/badge/Markets-USA%2C%20BRICS%2C%20NATO-brightgreen.svg)

## ✨ Features

### 🌍 International Markets Support
- **BRICS Countries**: Brazil, Russia, India, China, South Africa, Egypt, Saudi Arabia, UAE, Argentina, Iran, Ethiopia
- **NATO Countries**: All 32 member states including USA, UK, Germany, France, Canada, Japan, Australia
- **Country Selection**: Choose individual countries or predefined groups
- **Market Indices**: Access major indices for each country (Nifty 50, Bovespa, DAX, FTSE, Nikkei, etc.)
- **Global Comparison**: Compare performance across regions

### 💱 Currency Conversion
- **Keep investment in USD** for consistent analysis
- **Display values in local currency**: EUR, GBP, INR, CNY, JPY, BRL, ZAR, CAD, AUD, and more
- **Manual rate entry**: Enter current exchange rate for accurate conversion
- **Real-time conversion**: All portfolio values, charts, and metrics shown in chosen currency
- **Visual indicators**: Clear labels showing which currency is being displayed

### 🎯 Portfolio Optimization
- **Mean-Variance Optimization** using Markowitz Modern Portfolio Theory
- **Max Sharpe Ratio** portfolio selection
- **Minimum Volatility** portfolio for risk-averse investors
- **Efficient Frontier** visualization with 3,000+ random portfolios
- Interactive allocation tables with weight breakdowns
- **Multi-currency support** (stocks from different exchanges)

### 🤖 Machine Learning
- **Random Forest Regressor** for next-day return prediction
- **Technical Indicators** as features:
  - Lagged returns (5d, 10d, 20d)
  - Moving averages (10d, 20d, 50d)
  - Volatility measures
  - Momentum indicators
- **Feature importance** analysis
- Model performance metrics (R², RMSE)

### ⚠️ Risk Analysis
- **Value at Risk (VaR)** - 95% confidence
- **Conditional VaR** (Expected Shortfall)
- **Maximum Drawdown** analysis
- **Sharpe Ratio** and **Sortino Ratio**
- **Beta** calculation vs S&P 500
- Risk level categorization

### 📈 Backtesting & Global Markets
- Portfolio performance comparison:
  - Optimized (Max Sharpe) Portfolio
  - Equal-Weight Portfolio
  - S&P 500 Benchmark
- **Global Markets Tab**:
  - Compare indices across regions
  - Cross-market correlation heatmap
  - Regional performance summaries
  - BRICS vs NATO comparison

## 🚀 Quick Start

### Installation

```bash
# Clone or download the project
cd quant-portfolio

# Install dependencies
pip install -r requirements.txt
```

### Run the Dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser at `http://localhost:8501`

## 📁 Usage Guide

### 1. Select Your Region

Choose from **USA**, **BRICS**, **NATO**, or **Custom Portfolio**:

#### 🇺🇸 USA Markets
- **Tech Giants**: AAPL, MSFT, GOOGL, AMZN, META
- **S&P 500 ETFs**: SPY, VOO, QQQ
- **US Indices**: S&P 500 (^GSPC), Dow Jones (^DJI), Nasdaq (^IXIC)
- **Blue Chips**: JNJ, PG, KO, WMT, etc.

#### 🏛️ BRICS Countries
Select from 11 member countries:
- **India**: Nifty 50 (^NSEI) - Reliance, TCS, Infosys
- **China**: SSE Composite (^SSEC), Hang Seng (^HSI)
- **Brazil**: Bovespa (^BVSP) - Petrobras, Vale
- **South Africa**: JSE Top 40 (^J200.JO)
- **Russia**: MOEX (limited), **Saudi Arabia**: Tadawul (^TASI)
- **UAE**: Abu Dhabi Index (^ADI), **Egypt**: EGX 30 (^CASE30)
- **Argentina**: MERVAL (^MERV)

#### 🌐 NATO Countries
Select from NATO member states:
- **Major Markets**: USA, UK, Germany, France, Canada
- **European NATO**: Italy, Spain, Netherlands, Norway, Poland, etc.
- **Asia Pacific**: Japan (Nikkei 225), South Korea (KOSPI), Australia (ASX 200)
- **Individual country selection** with indices and top stocks

### 2. Asset Type Selection
- **Indices**: Major market indices only
- **Stocks**: Individual stocks from selected countries
- **Mixed**: Both indices and stocks

### 3. Currency Conversion (Optional)
Keep your initial investment in **USD** but display values in your local currency:

1. Check **"Convert to Local Currency"** in the sidebar
2. Select your **Target Currency** (EUR, GBP, INR, CNY, JPY, BRL, etc.)
3. Enter the **Current Exchange Rate** (e.g., 1 USD = 0.92 EUR)
4. All portfolio values will be displayed in your selected currency

**Example**: With $10,000 USD investment and 0.92 EUR/USD rate:
- Backtest chart shows values in EUR (€9,200 starting value)
- Final portfolio values shown in EUR
- Investment remains USD-denominated for consistent analysis

### 4. Explore the Tabs

#### 📊 Efficient Frontier
- Visualize the risk-return tradeoff
- See the optimal portfolio allocation
- Compare Max Sharpe vs Min Volatility strategies
- Works with international assets!

#### 🤖 ML Predictions
- Train Random Forest models per stock
- View feature importance (which indicators matter most)
- See ML-based return predictions for portfolio hints

#### ⚠️ Risk Analysis
- View risk metrics for each stock
- Compare VaR across portfolio components
- See portfolio-level risk summary

#### 📈 Portfolio Backtest
- Compare optimized strategy vs buy-and-hold
- Track portfolio growth over time
- Analyze performance metrics side-by-side

#### 🌍 Global Markets (NEW!)
- **Compare Regions**: Americas, Europe, Asia Pacific, Emerging Markets
- **BRICS vs NATO**: Direct comparison between economic blocs
- **Correlation Heatmap**: See how markets move together
- **Performance Summary**: Total returns by country/region

## 📝 Technical Details

### Portfolio Optimization
Uses `scipy.optimize.minimize` with SLSQP method:
- **Objective**: Maximize Sharpe Ratio = (Return - Risk Free Rate) / Volatility
- **Constraints**: Weights sum to 1, long-only positions (0 ≤ w ≤ 1)

### ML Model
- **Algorithm**: Random Forest Regressor (100 trees)
- **Features**: 10+ technical indicators
- **Target**: Next-day return
- **Validation**: Walk-forward time series split

### Risk Metrics
| Metric | Description |
|--------|-------------|
| VaR 95% | Maximum expected loss at 95% confidence |
| CVaR | Expected loss beyond VaR threshold |
| Sharpe Ratio | Risk-adjusted return measure |
| Beta | Systematic risk vs market |
| Max Drawdown | Largest peak-to-trough decline |

## 📈 Sample Output

### Efficient Frontier
```
Optimal Portfolio (Max Sharpe):
- Expected Return: 18.5%
- Volatility: 22.3%
- Sharpe Ratio: 0.72
```

### ML Prediction
```
Model Performance (AAPL):
- R² Score: 0.034 (market is hard to predict!)
- Top Feature: 20-day returns
- Predicted next-day: +0.15%
```

### Risk Metrics
```
Portfolio Risk Profile:
- Annual Return: 16.2%
- Volatility: 20.5%
- Sharpe Ratio: 0.74
- Max Drawdown: -25.3%
- VaR (95%): -2.1%
```

## 📝 File Structure

```
quant-portfolio/
├── app.py              # Main Streamlit dashboard with international support
├── data.py             # Data fetching utilities (yfinance)
├── portfolio.py        # MPT optimization algorithms
├── ml_predictor.py     # ML return prediction
├── risk.py             # Risk metrics calculation
├── market_config.py    # 🆕 International market definitions (BRICS, NATO, indices)
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

### market_config.py
Contains comprehensive mappings for:
- **BRICS_COUNTRIES**: 11 member states with indices, stocks, exchange suffixes
- **NATO_COUNTRIES**: 32 member states with market data
- **GLOBAL_INDICES**: Major indices by region (Americas, Europe, Asia, Emerging)
- Helper functions for country/region data retrieval

## 📝 Key Concepts

### Modern Portfolio Theory (MPT)
Developed by Harry Markowitz (1952), MPT demonstrates that diversification can reduce portfolio risk without sacrificing returns. The efficient frontier represents portfolios with optimal risk-return profiles.

### Sharpe Ratio
Measures risk-adjusted return:
```
Sharpe = (Portfolio Return - Risk Free Rate) / Portfolio Volatility
```
Higher = better risk-adjusted performance.

### Value at Risk (VaR)
Estimates potential loss: "We are 95% confident losses will not exceed X% in the next day."

### Random Forest for Returns
While markets are largely efficient, ML can capture short-term patterns in technical indicators. Features like momentum, volatility clustering, and mean-reversion tendencies provide predictive signal.

## 🚀 Future Enhancements

- [ ] Add support for short selling
- [ ] Include transaction cost modeling
- [ ] Add more ML models (LSTM, XGBoost)
- [ ] Monte Carlo simulation for VaR
- [ ] Sector-based constraints
- [ ] Rebalancing schedule optimization

## 📚 Resources

- **Modern Portfolio Theory**: [Investopedia](https://www.investopedia.com/terms/m/modernportfoliotheory.asp)
- **Sharpe Ratio**: [Wikipedia](https://en.wikipedia.org/wiki/Sharpe_ratio)
- **Value at Risk**: [Wikipedia](https://en.wikipedia.org/wiki/Value_at_risk)
- **Random Forest**: [Scikit-Learn Docs](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestRegressor.html)

## ⚠️ Disclaimer

This project is for **educational purposes only**. It does not constitute financial advice. Always consult a qualified financial advisor before making investment decisions. Past performance does not guarantee future results.

## 📝 License

MIT License - Feel free to use for learning and research!

---

Built with ❤️ using Python, Streamlit, and scikit-learn
