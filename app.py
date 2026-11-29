
import streamlit as st
from project1 import financial_data
import plotly.express as px
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Financial Dashboard",
    layout="wide"
)

# Custom styling
st.markdown("""
<style>
/* Main background */
.stApp {
    background-color: #1B2347;
}

/* Main headings */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #FFFFFF !important;
}

/* Main text */
.stApp p,
.stApp .stCaption {
    color: #FFFFFF !important;
}

/* Company name and fiscal year */
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p,
[data-testid="stCaptionContainer"] span {
    color: #FFFFFF !important;
    opacity: 1 !important;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border-left: 3px solid #5B8DEF;
    padding: 12px;
    border-radius: 8px;
}

/* Metric values */
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] div {
    color: #1B2347 !important;
    font-size: 1.35rem !important;
    font-weight: 600 !important;
}

/* Metric labels */
[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #1B2347 !important;
    font-size: 0.9rem !important;
}

/* Metric supporting text */
[data-testid="stMetricDelta"] {
    color: #1B2347 !important;
}

/* Dividers */
hr {
    border-color: #3A456F !important;
}

/* Center column spacing */
.center-spacer {
    height: 30vh;
}
</style>
""", unsafe_allow_html=True)

# Dashboard heading
st.title("Financial Dashboard")
st.caption(
    f"{financial_data['company_name']} | "
    f"Fiscal Year {financial_data['fiscal_year']}"
)

# Main layout
left, center, right = st.columns([1.2, 1.5, 1.2])

# Left: financial statements
with left:
    st.subheader("P&L")

    st.metric(
        "Turnover",
        f"€{financial_data['turnover']:,.2f}"
    )
    st.metric(
        "Gross Profit",
        f"€{financial_data['gross_profit']:,.2f}"
    )
    st.metric(
        "Operating Profit",
        f"€{financial_data['operating_profit']:,.2f}"
    )

    st.subheader("Balance Sheet")

    st.metric(
        "Total Assets",
        f"€{financial_data['total_assets']:,.2f}"
    )
    st.metric(
        "Total Liabilities",
        f"€{abs(financial_data['total_liabilities']):,.2f}"
    )
    st.metric(
        "Equity",
        f"€{financial_data['equity']:,.2f}"
    )

# Center: key financial indicators
with center:
    st.markdown(
        '<div class="center-spacer"></div>',
        unsafe_allow_html=True
    )

    st.subheader("Net Income")
    st.metric(
        "Net Profit/Loss",
        f"€{financial_data['net_income']:,.2f}"
    )

    st.subheader("Net Worth (Equity)")
    st.metric(
        "Equity",
        f"€{financial_data['equity']:,.2f}"
    )

# Right: forecast assumptions
with right:
    st.subheader("Forecast")
    st.caption("Projection period: 2026–2028")

    st.markdown("#### Revenue and costs")

    revenue_growth = st.slider(
        "Annual revenue growth (%)",
        min_value=-20.0,
        max_value=50.0,
        value=5.0,
        step=1.0,
        key="fc_growth"
    ) / 100

    historical_cogs_ratio = (
        (financial_data["turnover"] - financial_data["gross_profit"])
        / financial_data["turnover"] * 100
        if financial_data["turnover"] != 0 else 0.0
    )

    historical_expenses_ratio = (
        (financial_data["gross_profit"] - financial_data["operating_profit"])
        / financial_data["turnover"] * 100
        if financial_data["turnover"] != 0 else 0.0
    )

    cogs_ratio = st.slider(
        "Cost of goods (% of revenue)",
        min_value=0.0,
        max_value=100.0,
        value=float(max(0, min(100, historical_cogs_ratio))),
        step=1.0,
        key="fc_cogs"
    ) / 100

    expenses_ratio = st.slider(
        "Operating expenses (% of revenue)",
        min_value=0.0,
        max_value=150.0,
        value=float(max(0, min(150, historical_expenses_ratio))),
        step=1.0,
        key="fc_expenses"
    ) / 100

    st.markdown("#### Other assumptions")

    interest_ratio = st.slider(
        "Interest (% of revenue)",
        min_value=0.0,
        max_value=20.0,
        value=0.0,
        step=0.5,
        key="fc_interest"
    ) / 100

    tax_rate = st.slider(
        "Tax rate (%)",
        min_value=0.0,
        max_value=40.0,
        value=12.5,
        step=0.5,
        key="fc_tax"
    ) / 100

    dividend_payout = st.slider(
        "Net profit paid as dividends (%)",
        min_value=0.0,
        max_value=100.0,
        value=0.0,
        step=5.0,
        key="fc_dividends"
    ) / 100

    debt_growth = st.slider(
        "Liabilities growth (%)",
        min_value=-20.0,
        max_value=50.0,
        value=0.0,
        step=1.0,
        key="fc_debt"
    ) / 100

    st.caption(
        "Cost assumptions initially use the 2025 figures. "
        "Tax, growth, dividends and liabilities growth are editable."
    )

# Build the three-year forecast
base_revenue = financial_data["turnover"]
base_equity = financial_data["equity"]
base_liabilities = abs(financial_data["total_liabilities"])

forecast_rows = []
balance_rows = []

previous_equity = base_equity
previous_liabilities = base_liabilities
previous_revenue = base_revenue

for year in range(
    int(financial_data["fiscal_year"]) + 1,
    int(financial_data["fiscal_year"]) + 4
):
    revenue = previous_revenue * (1 + revenue_growth)

    cogs = revenue * cogs_ratio
    gross_profit = revenue - cogs

    operating_expenses = revenue * expenses_ratio
    operating_profit = gross_profit - operating_expenses

    interest = revenue * interest_ratio
    profit_before_tax = operating_profit - interest
    tax = max(0, profit_before_tax) * tax_rate
    net_income = profit_before_tax - tax

    dividends = max(0, net_income) * dividend_payout
    retained_profit = net_income - dividends

    projected_equity = previous_equity + retained_profit
    projected_liabilities = previous_liabilities * (1 + debt_growth)

    # Keep the projected Balance Sheet balanced
    projected_assets = projected_equity + projected_liabilities

    # Preserve the previous asset mix where possible
    previous_assets = (
        financial_data["total_assets"]
        if year == int(financial_data["fiscal_year"]) + 1
        else balance_rows[-1]["Total Assets"]
    )

    current_asset_share = (
        financial_data["current_assets"] / previous_assets
        if previous_assets != 0 else 1.0
    )
    current_asset_share = max(0.0, min(1.0, current_asset_share))

    projected_current_assets = projected_assets * current_asset_share
    projected_non_current_assets = (
        projected_assets - projected_current_assets
    )

    current_liability_share = (
        abs(financial_data["current_liabilities"]) / base_liabilities
        if base_liabilities != 0 else 1.0
    )
    current_liability_share = max(
        0.0, min(1.0, current_liability_share)
    )

    projected_current_liabilities = (
        projected_liabilities * current_liability_share
    )
    projected_non_current_liabilities = (
        projected_liabilities - projected_current_liabilities
    )

    forecast_rows.append({
        "Year": year,
        "Revenue": revenue,
        "Gross Profit": gross_profit,
        "Operating Profit": operating_profit,
        "Interest Expense": interest,
        "Tax Expense": tax,
        "Net Income": net_income,
        "Dividends": dividends,
    })

    balance_rows.append({
        "Year": year,
        "Current Assets": projected_current_assets,
        "Non-Current Assets": projected_non_current_assets,
        "Total Assets": projected_assets,
        "Current Liabilities": projected_current_liabilities,
        "Non-Current Liabilities": projected_non_current_liabilities,
        "Total Liabilities": projected_liabilities,
        "Equity": projected_equity,
    })

    previous_revenue = revenue
    previous_equity = projected_equity
    previous_liabilities = projected_liabilities

# Financial Performance section
st.divider()
st.subheader("Financial Performance")

chart_left, chart_right = st.columns(2)

# Forecast charts and tables
st.divider()
st.subheader("Forecast Overview")

forecast_df = pd.DataFrame(forecast_rows)
balance_df = pd.DataFrame(balance_rows)

forecast_chart_left, forecast_chart_right = st.columns(2)

with forecast_chart_left:
    st.markdown("#### Revenue and Net Income")

    fig_forecast = px.line(
        forecast_df,
        x="Year",
        y=["Revenue", "Net Income"],
        markers=True,
        color_discrete_map={
            "Revenue": "#5B8DEF",
            "Net Income": "#55A6A0",
        },
    )

    fig_forecast.update_layout(
        template="plotly_white",
        height=350,
        xaxis_title=None,
        yaxis_title="Amount (€)",
        legend_title=None,
        margin=dict(l=10, r=10, t=20, b=10),
    )

    st.plotly_chart(
        fig_forecast,
        use_container_width=True
    )

with forecast_chart_right:
    st.markdown("#### Equity and Liabilities")

    fig_balance = px.line(
        balance_df,
        x="Year",
        y=["Equity", "Total Liabilities"],
        markers=True,
        color_discrete_map={
            "Equity": "#55A6A0",
            "Total Liabilities": "#D98B78",
        },
    )

    fig_balance.update_layout(
        template="plotly_white",
        height=350,
        xaxis_title=None,
        yaxis_title="Amount (€)",
        legend_title=None,
        margin=dict(l=10, r=10, t=20, b=10),
    )

    st.plotly_chart(
        fig_balance,
        use_container_width=True
    )

# Projected Income Statement
st.markdown("#### Projected Income Statement")

income_display = forecast_df.copy()

money_columns = [
    "Revenue",
    "Gross Profit",
    "Operating Profit",
    "Interest Expense",
    "Tax Expense",
    "Net Income",
    "Dividends",
]

for column in money_columns:
    income_display[column] = income_display[column].map(
        lambda value: f"€{value:,.2f}"
    )

st.dataframe(
    income_display,
    hide_index=True,
    use_container_width=True
)

# Projected Balance Sheet
st.markdown("#### Projected Balance Sheet")

balance_display = balance_df.copy()

balance_money_columns = [
    column for column in balance_display.columns
    if column != "Year"
]

for column in balance_money_columns:
    balance_display[column] = balance_display[column].map(
        lambda value: f"€{value:,.2f}"
    )

st.dataframe(
    balance_display,
    hide_index=True,
    use_container_width=True
)

# Profitability chart
profit_data = pd.DataFrame({
    "Indicator": [
        "Gross Profit",
        "Operating Profit",
        "Net Profit"
    ],
    "Amount": [
        financial_data["gross_profit"],
        financial_data["operating_profit"],
        financial_data["net_income"]
    ]
})

with chart_left:
    st.markdown("#### Profitability")

    fig_profit = px.bar(
        profit_data,
        x="Indicator",
        y="Amount",
        color="Indicator",
        color_discrete_map={
            "Gross Profit": "#4776A8",
            "Operating Profit": "#55A6A0",
            "Net Profit": "#77B77D"
        }
    )

    fig_profit.update_traces(
        texttemplate="€%{y:,.0f}",
        textposition="outside",
        cliponaxis=False
    )

    fig_profit.update_layout(
        template="plotly_white",
        showlegend=False,
        height=340,
        margin=dict(l=10, r=10, t=25, b=10),
        xaxis_title=None,
        yaxis_title=None
    )

    st.plotly_chart(
        fig_profit,
        use_container_width=True
    )

# Financial position chart
position_data = pd.DataFrame({
    "Indicator": [
        "Total Assets",
        "Total Liabilities",
        "Equity"
    ],
    "Amount": [
        financial_data["total_assets"],
        abs(financial_data["total_liabilities"]),
        financial_data["equity"]
    ]
})

with chart_right:
    st.markdown("#### Financial Position")

    fig_position = px.bar(
        position_data,
        x="Indicator",
        y="Amount",
        color="Indicator",
        color_discrete_map={
            "Total Assets": "#4776A8",
            "Total Liabilities": "#D98B78",
            "Equity": "#55A6A0"
        }
    )

    fig_position.update_traces(
        texttemplate="€%{y:,.0f}",
        textposition="outside",
        cliponaxis=False
    )

    fig_position.update_layout(
        template="plotly_white",
        showlegend=False,
        height=340,
        margin=dict(l=10, r=10, t=25, b=10),
        xaxis_title=None,
        yaxis_title=None
    )

    st.plotly_chart(
        fig_position,
        use_container_width=True
    )

# Financial ratios
st.divider()
st.subheader("Financial Ratios")

ratio_columns = st.columns(5)

ratios = [
    ("ROCE", financial_data["roce"], "%"),
    ("ROE", financial_data["roe"], "%"),
    ("Net Margin", financial_data["net_margin"], "%"),
    ("Operating Margin", financial_data["operating_margin"], "%"),
    ("Current Ratio", financial_data["current_ratio"], "x"),
]

for column, (name, value, unit) in zip(ratio_columns, ratios):
    with column:
        if value is None:
            st.metric(name, "N/A")
        else:
            st.metric(name, f"{value:.2f}{unit}")
