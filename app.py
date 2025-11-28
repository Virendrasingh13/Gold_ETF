# =============================================
# GOLD vs ETF ANALYSIS DASHBOARD (Streamlit)
# =============================================
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px

st.set_page_config(page_title="Gold ETF Dashboard", layout="wide")

# ==========================
# LOAD DATA
# ==========================
@st.cache_data
def load_data():
    merged = pd.read_csv("merged_gold_etf.csv", parse_dates=["Date"])
    features = pd.read_csv("target_features.csv", parse_dates=["Date"])
    return merged, features

merged, features = load_data()

# Sidebar
st.sidebar.title("Filters")

# Use the features date range as the default since it has calculated metrics
default_start = features['Date'].min() if len(features) > 0 else merged['Date'].min()
default_end = merged['Date'].max()

start_date = st.sidebar.date_input("Start Date", default_start)
end_date   = st.sidebar.date_input("End Date", default_end)

df = merged[(merged["Date"] >= pd.to_datetime(start_date)) &
            (merged["Date"] <= pd.to_datetime(end_date))]

features_df = features[(features["Date"] >= pd.to_datetime(start_date)) &
                       (features["Date"] <= pd.to_datetime(end_date))]

# ==========================
# HEADER
# ==========================
st.title("🏆 Gold ETF Tracking Analysis Dashboard")
st.markdown("### Compare Nippon, Kotak, SBI Gold ETFs with Gold Spot Price")

# ==========================
# 1. Price Comparison Chart
# ==========================
st.subheader("📌 Gold Spot vs ETF Prices")

# Create figure with secondary y-axis
import plotly.graph_objects as go
from plotly.subplots import make_subplots

fig = make_subplots(specs=[[{"secondary_y": True}]])

# Add Gold Spot on primary y-axis
fig.add_trace(
    go.Scatter(x=df["Date"], y=df["GoldSpot"], name="Gold Spot", line=dict(color="gold", width=2)),
    secondary_y=False,
)

# Add ETFs on secondary y-axis
fig.add_trace(
    go.Scatter(x=df["Date"], y=df["Nippon"], name="Nippon", line=dict(color="red")),
    secondary_y=True,
)

fig.add_trace(
    go.Scatter(x=df["Date"], y=df["Kotak"], name="Kotak", line=dict(color="blue")),
    secondary_y=True,
)

fig.add_trace(
    go.Scatter(x=df["Date"], y=df["SBI"], name="SBI", line=dict(color="green")),
    secondary_y=True,
)

# Update axes titles
fig.update_xaxes(title_text="Date")
fig.update_yaxes(title_text="Gold Spot Price (₹/10g)", secondary_y=False)
fig.update_yaxes(title_text="ETF Price (₹)", secondary_y=True)

fig.update_layout(title="Daily Price Comparison (Dual Y-Axis)", hovermode="x unified")

st.plotly_chart(fig, use_container_width=True)

# ==========================
# 2. Normalized Price Chart
# ==========================
st.subheader("📌 Normalized Prices (Base = 100)")

norm_df = df.copy()
for col in ["GoldSpot", "Nippon", "Kotak", "SBI"]:
    norm_df[col] = norm_df[col] / norm_df[col].iloc[0] * 100

fig = px.line(norm_df, x="Date",
              y=["GoldSpot", "Nippon", "Kotak", "SBI"],
              title="Normalized Comparison (Growth Trend)")

st.plotly_chart(fig, use_container_width=True)

# ==========================
# 3. Daily Returns
# ==========================
st.subheader("📌 Daily Returns Comparison")

ret_cols = ["Gold_Return", "Nippon_Return", "Kotak_Return", "SBI_Return"]
fig = px.line(features_df, x="Date", y=ret_cols, title="Daily Returns")
st.plotly_chart(fig, use_container_width=True)

# ==========================
# 4. Rolling Correlation (30-day)
# ==========================
st.subheader("📌 Rolling Correlation (30-Day Window)")

roll_cols = ["Nippon_RollCorr", "Kotak_RollCorr", "SBI_RollCorr"]

fig = px.line(features_df, x="Date", y=roll_cols,
              title="ETF Rolling Correlation with Gold")

st.plotly_chart(fig, use_container_width=True)

# ==========================
# 5. Rolling Volatility
# ==========================
st.subheader("📌 Rolling Volatility (30-Day Std Dev)")

vol_cols = ["Gold_RollVol", "Nippon_RollVol", "Kotak_RollVol", "SBI_RollVol"]

fig = px.line(features_df, x="Date", y=vol_cols,
              title="Rolling Volatility (Risk Measure)")

st.plotly_chart(fig, use_container_width=True)

# ==========================
# 6. Tracking Error
# ==========================
st.subheader("📌 ETF Tracking Error")

te_cols = ["Nippon_RollTE", "Kotak_RollTE", "SBI_RollTE"]

fig = px.line(features_df, x="Date", y=te_cols,
              title="Rolling Tracking Error (Lower = Better Tracking)")

st.plotly_chart(fig, use_container_width=True)

# ==========================
# 7. Cumulative Returns
# ==========================
st.subheader("📌 Cumulative Returns")

cum_cols = ["Gold_Cum", "Nippon_Cum", "Kotak_Cum", "SBI_Cum"]

fig = px.line(features_df, x="Date", y=cum_cols, title="Cumulative Returns")

st.plotly_chart(fig, use_container_width=True)

# ==========================
# 8. ETF Ranking Section
# ==========================
st.subheader("🏅 ETF Performance Ranking")

avg_corr = {
    "Nippon": features_df["Nippon_RollCorr"].mean(),
    "Kotak": features_df["Kotak_RollCorr"].mean(),
    "SBI": features_df["SBI_RollCorr"].mean()
}

lowest_te = {
    "Nippon": features_df["Nippon_RollTE"].mean(),
    "Kotak": features_df["Kotak_RollTE"].mean(),
    "SBI": features_df["SBI_RollTE"].mean()
}

ranking_df = pd.DataFrame({
    "ETF": ["Nippon", "Kotak", "SBI"],
    "Avg Correlation": avg_corr.values(),
    "Avg Tracking Error": lowest_te.values()
})

st.dataframe(ranking_df.style.highlight_max(subset=["Avg Correlation"], color="lightgreen")
                              .highlight_min(subset=["Avg Tracking Error"], color="lightgreen"))

# Show Conclusion
best_etf = max(avg_corr, key=avg_corr.get)
st.success(f"🏆 **Best Tracking ETF: {best_etf} Gold ETF**")

