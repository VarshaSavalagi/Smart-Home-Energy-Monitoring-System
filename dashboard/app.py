import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Smart Energy Monitoring", layout="wide")

st.title("⚡ Smart Energy Monitoring System")

file_path = "data/energy_log.csv"

# ---- FILE CHECK ----
if not os.path.exists(file_path):
    st.error("CSV file not found. Run simulation first.")
    st.stop()

df = pd.read_csv(file_path)

if df.empty:
    st.warning("No data available yet. Start publisher.")
    st.stop()

# ---- COLUMN CHECK ----
required_cols = ["time", "power", "energy", "cost", "alert"]
for col in required_cols:
    if col not in df.columns:
        st.error(f"Missing column: {col}")
        st.stop()

# ---- DATA CLEANING ----
df["time"] = pd.to_datetime(df["time"])

# ---- METRICS ----
col1, col2, col3 = st.columns(3)

col1.metric("⚡ Power (W)", f"{df['power'].iloc[-1]:.0f}")
col2.metric("🔋 Energy (kWh)", f"{df['energy'].iloc[-1]:.4f}")
col3.metric("💰 Cost (₹)", f"{df['cost'].iloc[-1]:.2f}")

# ---- ALERT STATUS ----
latest_alert = df["alert"].iloc[-1]

if latest_alert == "HIGH_LOAD":
    st.error("⚠️ High Power Consumption Detected")
elif latest_alert == "IDLE_WASTE":
    st.warning("⚠️ Possible Energy Waste (Idle Load)")
else:
    st.success("✅ System Operating Normally")

# ---- POWER GRAPH ----
st.subheader("📊 Power Consumption (Watts vs Time)")
st.caption("X-axis = Time | Y-axis = Power in Watts")

st.line_chart(df.set_index("time")["power"])

# ---- ENERGY GRAPH ----
st.subheader("📈 Energy Usage (kWh vs Time)")
st.caption("Cumulative energy consumption over time")

st.line_chart(df.set_index("time")["energy"])

# ---- COST GRAPH ----
st.subheader("💰 Cost Estimation (₹ vs Time)")
st.caption("Estimated electricity cost based on usage")

st.line_chart(df.set_index("time")["cost"])

# ---- RAW DATA ----
st.subheader("📄 Raw Data")
st.dataframe(df.tail(20))

# ---- INSIGHTS ----
st.subheader("🧠 Insights")

avg_power = df["power"].mean()
max_power = df["power"].max()

st.write(f"• Average Power Consumption: {avg_power:.2f} W")
st.write(f"• Peak Power Usage: {max_power:.2f} W")

if max_power > 2000:
    st.write("• High peak usage detected → Possible heavy appliance usage (AC, Heater)")
if avg_power < 100:
    st.write("• Low average usage → Energy efficient behavior")

# ---- AUTO REFRESH ----
st.caption("Auto-refresh every few seconds for real-time monitoring")