import streamlit as st
import pandas as pd

# Fetch functions included here...

#Noise Reduction & FilteringBefore feeding data to the Markov model:

df_mvrvz['smoothed'] = df_mvrvz['value'].rolling(14, min_periods=1).mean()
df_funding['avg'] = df_funding['fundingRate'].rolling(7).mean()
df_altseason['smoothed'] = df_altseason['value'].rolling(10).mean()

st.title("BTC Cycle Top & Alt Season Monitor")

st.subheader("On-Chain & Derivatives Signals")
st.line_chart(df_mvrvz.set_index('t')['smoothed'], label="MVRV-Z (14d MA)")
st.line_chart(df_funding.set_index('t')['avg'], label="Funding Rate (7d Avg)")
st.line_chart(df_altseason.set_index('t')['smoothed'], label="Alt Season Index (10d MA)")

# Markov probabilities:
st.subheader("Predicted Cycle Probabilities")
top_prob = st.slider("BTC Top Probability", min_value=0.0, max_value=100.0, value=50.0)
alt_prob = st.slider("Alt Season Probability", min_value=0.0, max_value=100.0, value=30.0)
st.write(f"BTC Top Chance: {top_prob:.1f}%")
st.write(f"Alt Season Chance: {alt_prob:.1f}%")
