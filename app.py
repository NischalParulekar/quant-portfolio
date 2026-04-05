"""
Streamlit Dashboard for Portfolio Optimization and Risk Analysis.
International Markets Edition - Supports BRICS, NATO, USA markets.
Main entry point for the application.
"""
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

# Import our modules
from data import (
    fetch_stock_data, calculate_returns, calculate_annualized_stats,
    get_sp500_data, validate_tickers, fetch_indices_by_region,
    fetch_country_assets, fetch_global_indices, get_available_countries,
    get_country_index
)
from portfolio import optimize_sharpe_ratio, minimize_volatility, generate_efficient_frontier, generate_random_portfolios, portfolio_performance
from ml_predictor import train_predictor, get_ensemble_prediction
from risk import calculate_all_metrics, calculate_portfolio_risk_metrics, get_risk_level
from market_config import GLOBAL_INDICES, BRICS_COUNTRIES, NATO_COUNTRIES

# Page config
st.set_page_config(
    page_title="Portfolio Optimizer",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
    }
    .stTabs [data-baseweb="tab"] {
        font-size: 1.1rem;
        font-weight: 500;
    }
</style>
""", unsafe_allow_html=True)


def main():
    # Header
    st.markdown('<div class="main-header">📈 ML-Powered Portfolio Optimizer</div>', unsafe_allow_html=True)
    st.markdown("*Modern Portfolio Theory + Machine Learning for Smart Investment Decisions*")
    st.divider()

    # Sidebar
    with st.sidebar:
        st.header("🌍 Market Selection")

        # Region selection
        region = st.selectbox(
            "Select Region",
            ["USA", "BRICS", "NATO", "Custom Portfolio"],
            help="Choose a region to analyze"
        )

        tickers = []
        selected_countries = []

        if region == "USA":
            st.subheader("📊 US Markets")
            us_presets = {
                "Tech Giants": ["AAPL", "MSFT", "GOOGL", "AMZN", "META"],
                "S&P 500 ETFs": ["SPY", "VOO", "IVV", "QQQ", "DIA"],
                "Dow Jones": ["AAPL", "MSFT", "UNH", "GS", "HD", "MCD", "CAT", "V", "BA", "AMGN"],
                "Crypto/Tech Mix": ["AAPL", "MSFT", "COIN", "NVDA", "AMD", "TSLA"],
                "Blue Chip": ["JNJ", "PG", "KO", "WMT", "DIS", "VZ", "PFE", "MRK"],
                "US Indices": ["^GSPC", "^DJI", "^IXIC", "^RUT"]
            }
            us_preset = st.selectbox("US Portfolio", list(us_presets.keys()))
            tickers = us_presets[us_preset]
            st.caption(f"Selected: {', '.join(tickers)}")

        elif region == "BRICS":
            st.subheader("🏛️ BRICS Countries")
            brics_countries = list(BRICS_COUNTRIES.keys())

            # Multi-select for BRICS countries
            selected_countries = st.multiselect(
                "Select BRICS Countries",
                brics_countries,
                default=["India", "China", "Brazil"],
                help="Choose BRICS countries to include"
            )

            # Asset type selection
            asset_type = st.radio(
                "Asset Type",
                ["Indices", "Stocks", "Mixed"],
                horizontal=True
            )

            # Build ticker list from selected countries
            for country in selected_countries:
                if country in BRICS_COUNTRIES:
                    country_data = BRICS_COUNTRIES[country]
                    if asset_type in ["Indices", "Mixed"] and country_data.get("index"):
                        tickers.append(country_data["index"])
                    if asset_type in ["Stocks", "Mixed"] and country_data.get("sample_stocks"):
                        tickers.extend(country_data["sample_stocks"][:2])

            if tickers:
                st.caption(f"Assets: {', '.join(tickers[:8])}{'...' if len(tickers) > 8 else ''}")

        elif region == "NATO":
            st.subheader("🌐 NATO Countries")

            # Sub-regions within NATO
            nato_region = st.selectbox(
                "NATO Region",
                ["All NATO", "Major Markets (US, UK, DE, FR, CA)", "European NATO", "Custom Select"]
            )

            if nato_region == "All NATO":
                selected_countries = list(NATO_COUNTRIES.keys())[:15]  # Limit to first 15
            elif nato_region == "Major Markets (US, UK, DE, FR, CA)":
                selected_countries = ["USA", "United Kingdom", "Germany", "France", "Canada"]
            elif nato_region == "European NATO":
                selected_countries = ["United Kingdom", "Germany", "France", "Italy", "Spain",
                                     "Netherlands", "Belgium", "Norway", "Denmark", "Sweden", "Poland"]
            else:
                # Custom select
                selected_countries = st.multiselect(
                    "Select NATO Countries",
                    list(NATO_COUNTRIES.keys()),
                    default=["USA", "United Kingdom", "Germany"]
                )

            # Asset type selection
            asset_type = st.radio(
                "Asset Type",
                ["Indices", "Stocks", "Mixed"],
                horizontal=True,
                key="nato_asset"
            )

            # Build ticker list
            for country in selected_countries:
                if country in NATO_COUNTRIES:
                    country_data = NATO_COUNTRIES[country]
                    if asset_type in ["Indices", "Mixed"] and country_data.get("index"):
                        tickers.append(country_data["index"])
                    if asset_type in ["Stocks", "Mixed"] and country_data.get("sample_stocks"):
                        tickers.extend(country_data["sample_stocks"][:2])

            if tickers:
                st.caption(f"Assets: {', '.join(tickers[:8])}{'...' if len(tickers) > 8 else ''}")

        else:  # Custom Portfolio
            st.subheader("📁 Custom Portfolio")

            # Predefined stock lists
            stock_presets = {
                "Tech Giants": ["AAPL", "MSFT", "GOOGL", "AMZN", "META"],
                "Dow Jones": ["AAPL", "MSFT", "UNH", "GS", "HD", "MCD", "CAT", "V", "BA", "AMGN"],
                "Crypto/Tech Mix": ["AAPL", "MSFT", "COIN", "NVDA", "AMD", "TSLA"],
                "Blue Chip": ["JNJ", "PG", "KO", "WMT", "DIS", "VZ", "PFE", "MRK"],
                "Emerging Markets ETF": ["EEM", "VWO", "IEMG", "BKF", "EWZ", "INDA", "MCHI"],
                "Europe ETFs": ["VGK", "IEV", "EZU", "EWG", "EWQ", "EWU"],
                "Custom": []
            }

            preset = st.selectbox("Quick Select Portfolio", list(stock_presets.keys()))

            if preset == "Custom":
                tickers_input = st.text_input(
                    "Enter Tickers (comma-separated)",
                    value="AAPL, MSFT, GOOGL, AMZN",
                    help="Enter stock symbols separated by commas. Use ^ prefix for indices (e.g., ^GSPC)"
                )
                tickers = [t.strip().upper() for t in tickers_input.split(",")]
            else:
                tickers = stock_presets[preset]
                st.caption(f"Selected: {', '.join(tickers)}")

        # Date range
        st.subheader("📅 Date Range")
        col1, col2 = st.columns(2)
        with col1:
            start_date = st.date_input("Start", value=pd.to_datetime("2022-01-01"))
        with col2:
            end_date = st.date_input("End", value=pd.to_datetime("2024-12-31"))

        # Investment amount
        st.subheader("💰 Investment")
        investment = st.number_input(
            "Initial Investment (USD)",
            min_value=1000,
            value=10000,
            step=1000
        )

        # Currency Conversion
        st.subheader("💱 Currency Display")
        use_conversion = st.checkbox("Convert to Local Currency", value=False)

        currency_code = "USD"
        conversion_rate = 1.0

        if use_conversion:
            col_curr1, col_curr2 = st.columns(2)
            with col_curr1:
                currency_code = st.selectbox(
                    "Target Currency",
                    ["EUR", "GBP", "INR", "CNY", "JPY", "BRL", "ZAR", "CAD", "AUD", "CHF", "SEK", "NOK", "PLN", "TRY", "AED", "SAR"],
                    index=0
                )
            with col_curr2:
                conversion_rate = st.number_input(
                    f"Rate (1 USD = ? {currency_code})",
                    min_value=0.01,
                    value=0.92 if currency_code == "EUR" else (
                        83.0 if currency_code == "INR" else (
                            7.2 if currency_code == "CNY" else (
                                150.0 if currency_code == "JPY" else 1.0
                            )
                        )
                    ),
                    step=0.01,
                    format="%.4f"
                )

            st.caption(f"Displaying values in **{currency_code}** (1 USD = {conversion_rate:.4f} {currency_code})")

            # Show reference rates
            with st.expander("💡 Reference Exchange Rates (approximate)"):
                st.markdown("""
                | Currency | Approx. Rate (1 USD) |
                |----------|---------------------|
                | EUR (€)  | ~0.92 |
                | GBP (£)  | ~0.79 |
                | INR (₹)  | ~83.0 |
                | CNY (¥)  | ~7.2 |
                | JPY (¥)  | ~150 |
                | BRL (R$) | ~5.0 |
                | CAD (C$) | ~1.35 |
                | AUD (A$) | ~1.52 |
                | CHF (Fr) | ~0.88 |
                """)
                st.caption("*Rates shown for reference only. Enter current rates above.*")
        else:
            st.caption("Values displayed in **USD**")

        # Risk-free rate
        st.subheader("📊 Risk Settings")
        risk_free_rate = st.slider(
            "Risk-Free Rate (%)",
            min_value=0.0,
            max_value=10.0,
            value=4.5,
            step=0.1
        ) / 100

        st.divider()

    # Main content
    if len(tickers) < 2:
        st.warning("Please select at least 2 stocks for portfolio optimization.")
        return

    # Load data
    with st.spinner("🔄 Fetching market data..."):
        prices = fetch_stock_data(tickers, str(start_date), str(end_date))

        if prices.empty:
            st.error("❌ Could not fetch data. Please check ticker symbols.")
            return

        # Remove any columns with all NaN
        prices = prices.dropna(axis=1, how='all')
        valid_tickers = list(prices.columns)

        if len(valid_tickers) < 2:
            st.error("❌ Need at least 2 valid tickers with data.")
            return

        # Get market data for comparison
        spy_prices = get_sp500_data(str(start_date), str(end_date))

    # Calculate returns and statistics
    returns = calculate_returns(prices)
    mean_returns, cov_matrix = calculate_annualized_stats(returns)

    # Optimize portfolios
    with st.spinner("🧠 Running optimization algorithms..."):
        max_sharpe_result = optimize_sharpe_ratio(mean_returns, cov_matrix, risk_free_rate)
        min_vol_result = minimize_volatility(mean_returns, cov_matrix)

        # Generate efficient frontier
        ef_data = generate_efficient_frontier(mean_returns, cov_matrix, num_portfolios=100, risk_free_rate=risk_free_rate)
        random_portfolios = generate_random_portfolios(mean_returns, cov_matrix, num_portfolios=3000, risk_free_rate=risk_free_rate)

    # Tabs - Add Global Markets tab
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Efficient Frontier",
        "🤖 ML Predictions",
        "⚠️ Risk Analysis",
        "📈 Portfolio Backtest",
        "🌍 Global Markets"
    ])

    # Tab 1: Efficient Frontier
    with tab1:
        st.header("Modern Portfolio Theory Optimization")

        col1, col2 = st.columns([2, 1])

        with col1:
            # Efficient Frontier Plot
            fig = go.Figure()

            # Random portfolios as scatter
            fig.add_trace(go.Scatter(
                x=random_portfolios['volatility'] * 100,
                y=random_portfolios['return'] * 100,
                mode='markers',
                name='Random Portfolios',
                marker=dict(
                    size=5,
                    color=random_portfolios['sharpe'],
                    colorscale='Viridis',
                    showscale=True,
                    colorbar=dict(title='Sharpe Ratio')
                ),
                opacity=0.6
            ))

            # Efficient frontier line
            if not ef_data.empty:
                fig.add_trace(go.Scatter(
                    x=ef_data['volatility'] * 100,
                    y=ef_data['return'] * 100,
                    mode='lines',
                    name='Efficient Frontier',
                    line=dict(color='red', width=3)
                ))

            # Max Sharpe portfolio
            if max_sharpe_result['success']:
                fig.add_trace(go.Scatter(
                    x=[max_sharpe_result['volatility'] * 100],
                    y=[max_sharpe_result['expected_return'] * 100],
                    mode='markers',
                    name='Max Sharpe Ratio',
                    marker=dict(size=15, color='green', symbol='star')
                ))

            # Min Volatility portfolio
            if min_vol_result['success']:
                fig.add_trace(go.Scatter(
                    x=[min_vol_result['volatility'] * 100],
                    y=[min_vol_result['expected_return'] * 100],
                    mode='markers',
                    name='Min Volatility',
                    marker=dict(size=15, color='blue', symbol='diamond')
                ))

            fig.update_layout(
                title='Efficient Frontier - Risk vs Return',
                xaxis_title='Annualized Volatility (%)',
                yaxis_title='Annualized Expected Return (%)',
                template='plotly_white',
                height=500
            )

            st.plotly_chart(fig, use_container_width=True)

        with col2:
            st.subheader("🏆 Optimal Allocations")

            if max_sharpe_result['success']:
                st.markdown("**Max Sharpe Ratio Portfolio**")
                weights_df = pd.DataFrame({
                    'Asset': valid_tickers,
                    'Weight (%)': max_sharpe_result['weights'] * 100
                })
                weights_df = weights_df[weights_df['Weight (%)'] > 0.1].sort_values('Weight (%)', ascending=False)
                st.dataframe(weights_df, hide_index=True)

                st.metric("Expected Return", f"{max_sharpe_result['expected_return']*100:.2f}%")
                st.metric("Volatility", f"{max_sharpe_result['volatility']*100:.2f}%")
                st.metric("Sharpe Ratio", f"{max_sharpe_result['sharpe_ratio']:.3f}")

    # Tab 2: ML Predictions
    with tab2:
        st.header("Machine Learning Return Prediction")
        st.markdown("Using Random Forest to predict next-day returns based on technical indicators.")

        selected_ticker = st.selectbox("Select stock for prediction analysis", valid_tickers)

        if selected_ticker:
            with st.spinner(f"🔮 Training ML model for {selected_ticker}..."):
                ml_result = train_predictor(prices[selected_ticker], selected_ticker)

                if ml_result['success']:
                    col1, col2 = st.columns([2, 1])

                    with col1:
                        # Actual vs Predicted
                        fig = go.Figure()

                        pred_df = ml_result['predictions']
                        fig.add_trace(go.Scatter(
                            x=pred_df['date'],
                            y=pred_df['actual'] * 100,
                            mode='lines',
                            name='Actual Returns',
                            line=dict(color='blue')
                        ))
                        fig.add_trace(go.Scatter(
                            x=pred_df['date'],
                            y=pred_df['predicted'] * 100,
                            mode='lines',
                            name='Predicted Returns',
                            line=dict(color='red', dash='dash')
                        ))

                        fig.update_layout(
                            title=f'{selected_ticker}: Actual vs Predicted Returns',
                            xaxis_title='Date',
                            yaxis_title='Daily Return (%)',
                            template='plotly_white',
                            height=400
                        )
                        st.plotly_chart(fig, use_container_width=True)

                    with col2:
                        st.subheader("📊 Model Performance")
                        st.metric("R² Score (Test)", f"{ml_result['r2_test']:.4f}")
                        st.metric("RMSE", f"{ml_result['rmse_test']:.4f}")

                        st.subheader("🎯 Feature Importance")
                        top_features = ml_result['feature_importance'].head(5)
                        fig_feat = px.bar(
                            top_features,
                            x='importance',
                            y='feature',
                            orientation='h',
                            color='importance',
                            color_continuous_scale='Blues'
                        )
                        fig_feat.update_layout(height=250, showlegend=False)
                        st.plotly_chart(fig_feat, use_container_width=True)
                else:
                    st.warning(f"Could not train model: {ml_result.get('message', 'Unknown error')}")

        # Portfolio-level ML insights
        st.divider()
        st.subheader("💡 ML-Based Portfolio Insights")

        with st.spinner("🤔 Analyzing all stocks..."):
            predictions = get_ensemble_prediction(prices, valid_tickers)

            if not predictions.empty:
                pred_display = predictions.copy()
                pred_display['predicted_return'] = pred_display['predicted_return'] * 100
                pred_display = pred_display.sort_values('predicted_return', ascending=False)

                col1, col2 = st.columns(2)

                with col1:
                    st.markdown("**Predicted Returns (Next Day)**")
                    fig_pred = px.bar(
                        pred_display.reset_index(),
                        x='predicted_return',
                        y='index',
                        color='predicted_return',
                        color_continuous_scale='RdYlGn',
                        orientation='h'
                    )
                    fig_pred.update_layout(height=300, showlegend=False, yaxis_title='')
                    st.plotly_chart(fig_pred, use_container_width=True)

                with col2:
                    st.markdown("**Model Quality by Stock**")
                    st.dataframe(pred_display[['r2_score', 'model_quality']], use_container_width=True)

    # Tab 3: Risk Analysis
    with tab3:
        st.header("Risk Metrics Analysis")

        # Calculate metrics for each stock
        risk_data = []
        for ticker in valid_tickers:
            metrics = calculate_all_metrics(prices[ticker], spy_prices)
            if 'error' not in metrics:
                metrics['ticker'] = ticker
                risk_data.append(metrics)

        risk_df = pd.DataFrame(risk_data)

        if not risk_df.empty:
            col1, col2, col3 = st.columns(3)

            with col1:
                # Risk comparison chart
                fig = px.scatter(
                    risk_df,
                    x='annualized_volatility',
                    y='annualized_return',
                    size='sharpe_ratio',
                    color='max_drawdown',
                    hover_data=['ticker'],
                    title='Risk-Return Profile by Stock',
                    labels={
                        'annualized_volatility': 'Volatility (%)',
                        'annualized_return': 'Annual Return (%)',
                        'max_drawdown': 'Max Drawdown (%)'
                    },
                    color_continuous_scale='Reds'
                )
                fig.update_layout(height=400)
                st.plotly_chart(fig, use_container_width=True)

            with col2:
                # Risk metrics table
                st.subheader("📋 Risk Metrics")
                display_df = risk_df[['ticker', 'annualized_return', 'annualized_volatility', 'sharpe_ratio', 'max_drawdown']].copy()
                display_df.columns = ['Ticker', 'Return (%)', 'Vol (%)', 'Sharpe', 'Max DD (%)']
                display_df = display_df.round(2)
                st.dataframe(display_df, hide_index=True, use_container_width=True)

            with col3:
                # VaR comparison
                st.subheader("⚠️ Value at Risk (95%)")
                var_df = risk_df[['ticker', 'var_95', 'cvar_95']].copy()
                var_df.columns = ['Ticker', 'VaR (%)', 'CVaR (%)']
                var_df = var_df.round(2)

                fig_var = px.bar(
                    var_df,
                    x='Ticker',
                    y=['VaR (%)', 'CVaR (%)'],
                    barmode='group',
                    color_discrete_sequence=['#e74c3c', '#c0392b']
                )
                fig_var.update_layout(height=300)
                st.plotly_chart(fig_var, use_container_width=True)

            # Portfolio risk summary
            if max_sharpe_result['success']:
                st.divider()
                st.subheader("🎯 Optimized Portfolio Risk Profile")

                portfolio_metrics = calculate_portfolio_risk_metrics(
                    prices, max_sharpe_result['weights'], valid_tickers, spy_prices
                )

                cols = st.columns(5)
                metrics_display = [
                    ("💹 Return", f"{portfolio_metrics['annualized_return']:.2f}%"),
                    ("📊 Volatility", f"{portfolio_metrics['annualized_volatility']:.2f}%"),
                    ("⭐ Sharpe", f"{portfolio_metrics['sharpe_ratio']:.2f}"),
                    ("📉 Max Drawdown", f"{portfolio_metrics['max_drawdown']:.2f}%"),
                    ("🎯 VaR (95%)", f"{portfolio_metrics['var_95']:.2f}%")
                ]

                for i, (label, value) in enumerate(metrics_display):
                    with cols[i]:
                        st.metric(label, value)

    # Tab 4: Backtest
    with tab4:
        st.header("Portfolio Backtest")
        st.markdown("Comparing optimized portfolio vs equal-weight vs S&P 500")

        # Calculate cumulative returns
        if max_sharpe_result['success']:
            # Optimized portfolio
            opt_returns = (returns * max_sharpe_result['weights']).sum(axis=1)
            opt_cum = (1 + opt_returns).cumprod()

            # Equal weight
            eq_weights = np.array([1/len(valid_tickers)] * len(valid_tickers))
            eq_returns = (returns * eq_weights).sum(axis=1)
            eq_cum = (1 + eq_returns).cumprod()

            # S&P 500
            spy_returns = spy_prices.pct_change().dropna()
            spy_cum = (1 + spy_returns).cumprod()

            # Plot
            fig = go.Figure()

            # Apply currency conversion to displayed values
            display_investment = investment * conversion_rate

            fig.add_trace(go.Scatter(
                x=opt_cum.index,
                y=opt_cum * display_investment,
                mode='lines',
                name='Max Sharpe Portfolio',
                line=dict(color='green', width=2)
            ))

            fig.add_trace(go.Scatter(
                x=eq_cum.index,
                y=eq_cum * display_investment,
                mode='lines',
                name='Equal Weight',
                line=dict(color='blue', width=2)
            ))

            fig.add_trace(go.Scatter(
                x=spy_cum.index,
                y=spy_cum * display_investment,
                mode='lines',
                name='S&P 500',
                line=dict(color='gray', width=2, dash='dash')
            ))

            # Dynamic title based on currency
            currency_symbol = "$" if currency_code == "USD" else ""
            fig.update_layout(
                title=f'Portfolio Growth (Starting: {currency_symbol}{display_investment:,.0f} {currency_code})',
                xaxis_title='Date',
                yaxis_title=f'Portfolio Value ({currency_code})',
                template='plotly_white',
                height=500,
                hovermode='x unified'
            )

            st.plotly_chart(fig, use_container_width=True)

            # Performance summary
            st.subheader("📊 Performance Summary")

            perf_data = []
            for name, ret_series in [
                ("Max Sharpe", opt_returns),
                ("Equal Weight", eq_returns),
                ("S&P 500", spy_returns)
            ]:
                # Ensure 1D array/Series and drop NaN
                if hasattr(ret_series, 'values'):
                    aligned_returns = pd.Series(ret_series.values.ravel(), index=ret_series.index).dropna()
                else:
                    aligned_returns = pd.Series(np.asarray(ret_series).ravel()).dropna()

                if len(aligned_returns) > 0:
                    total_ret = float((aligned_returns + 1).prod() - 1)
                    ann_ret = float(aligned_returns.mean() * 252)
                    ann_vol = float(aligned_returns.std() * np.sqrt(252))
                    sharpe = (ann_ret - risk_free_rate) / ann_vol if ann_vol > 0 else 0.0

                    # Convert final value to selected currency
                    final_value_usd = (1 + total_ret) * investment
                    final_value_converted = final_value_usd * conversion_rate
                    currency_symbol = "$" if currency_code == "USD" else ""

                    perf_data.append({
                        'Strategy': name,
                        'Total Return': f"{total_ret*100:.2f}%",
                        'Annualized Return': f"{ann_ret*100:.2f}%",
                        'Volatility': f"{ann_vol*100:.2f}%",
                        'Sharpe Ratio': f"{sharpe:.3f}",
                        'Final Value': f"{currency_symbol}{final_value_converted:,.2f} {currency_code}"
                    })

            perf_df = pd.DataFrame(perf_data)
            st.dataframe(perf_df, hide_index=True, use_container_width=True)

    # Tab 5: Global Markets
    with tab5:
        st.header("🌍 Global Markets Overview")
        st.markdown("Compare major market indices across BRICS, NATO, and global markets.")

        col1, col2 = st.columns([1, 2])

        with col1:
            st.subheader("🌐 Select Markets")

            # Region selection for global view
            global_region = st.selectbox(
                "View",
                ["All Regions", "Americas", "Europe", "Asia Pacific", "Emerging", "BRICS vs NATO"],
                key="global_region"
            )

            # Fetch global indices
            with st.spinner("🔄 Fetching global market data..."):
                if global_region == "BRICS vs NATO":
                    brics_indices = fetch_indices_by_region("BRICS", str(start_date), str(end_date))
                    nato_indices = fetch_indices_by_region("NATO", str(start_date), str(end_date))

                    # Combine
                    global_data = pd.DataFrame()
                    if not brics_indices.empty:
                        for col in brics_indices.columns:
                            global_data[f"BRICS: {col}"] = brics_indices[col]
                    if not nato_indices.empty:
                        for col in nato_indices.columns[:5]:  # Limit NATO indices
                            global_data[f"NATO: {col}"] = nato_indices[col]
                else:
                    category = None if global_region == "All Regions" else global_region
                    global_data = fetch_global_indices(str(start_date), str(end_date), category)

            if global_data.empty:
                st.warning("No data available for selected region. Some markets may have limited Yahoo Finance coverage.")
            else:
                st.success(f"Loaded {len(global_data.columns)} indices/markets")

        with col2:
            if not global_data.empty:
                # Normalize to 100 at start for comparison
                normalized = (global_data / global_data.iloc[0]) * 100

                fig = go.Figure()
                colors = px.colors.qualitative.Set1 + px.colors.qualitative.Set2 + px.colors.qualitative.Set3

                for i, col in enumerate(normalized.columns):
                    fig.add_trace(go.Scatter(
                        x=normalized.index,
                        y=normalized[col],
                        mode='lines',
                        name=col,
                        line=dict(width=2, color=colors[i % len(colors)])
                    ))

                fig.update_layout(
                    title='Global Market Performance (Normalized to 100)',
                    xaxis_title='Date',
                    yaxis_title='Index Value',
                    template='plotly_white',
                    height=500,
                    hovermode='x unified',
                    legend=dict(orientation="h", yanchor="bottom", y=-0.3)
                )

                st.plotly_chart(fig, use_container_width=True)

        # Regional Performance Summary
        if not global_data.empty:
            st.divider()
            st.subheader("📊 Regional Performance Summary")

            # Calculate returns
            perf_summary = []
            for col in global_data.columns:
                series = global_data[col].dropna()
                if len(series) > 30:
                    total_return = float((series.iloc[-1] / series.iloc[0] - 1) * 100)
                    volatility = float(series.pct_change().std() * np.sqrt(252) * 100)

                    perf_summary.append({
                        'Market/Index': col,
                        'Total Return (%)': f"{total_return:.2f}%",
                        'Annualized Vol (%)': f"{volatility:.2f}%",
                        'Trend': '📈' if total_return > 0 else '📉',
                        'Numeric Return': total_return
                    })

            if perf_summary:
                summary_df = pd.DataFrame(perf_summary)
                summary_df = summary_df.sort_values('Numeric Return', ascending=False)

                col1, col2 = st.columns([2, 1])

                with col1:
                    # Performance bar chart
                    fig_perf = px.bar(
                        summary_df,
                        x='Market/Index',
                        y='Numeric Return',
                        color='Numeric Return',
                        color_continuous_scale='RdYlGn',
                        title='Total Return by Market'
                    )
                    fig_perf.update_layout(height=350, showlegend=False, xaxis_tickangle=-45)
                    st.plotly_chart(fig_perf, use_container_width=True)

                with col2:
                    # Data table
                    display_df = summary_df[['Market/Index', 'Total Return (%)', 'Trend']].copy()
                    st.dataframe(display_df, hide_index=True, use_container_width=True)

        # Cross-Market Correlation
        if not global_data.empty and len(global_data.columns) >= 3:
            st.divider()
            st.subheader("🔗 Cross-Market Correlation")
            st.markdown("Correlation matrix showing how different markets move together.")

            returns_data = global_data.pct_change().dropna()

            if not returns_data.empty and len(returns_data.columns) >= 3:
                corr_matrix = returns_data.corr()

                fig_corr = px.imshow(
                    corr_matrix,
                    text_auto='.2f',
                    aspect='auto',
                    color_continuous_scale='RdBu_r',
                    zmin=-1,
                    zmax=1,
                    title='Market Correlation Heatmap'
                )
                fig_corr.update_layout(height=500)
                st.plotly_chart(fig_corr, use_container_width=True)


if __name__ == "__main__":
    main()
