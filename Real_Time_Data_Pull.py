import os
import requests
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#  Glassnode Setup
GLASSNODE_KEY = os.getenv("GLASSNODE_API_KEY", "YOUR_GLASSNODE_API_KEY")
def fetch_glassnode(metric, symbol="BTC", start='2025-01-01', interval='24h'):
    url = f"https://api.glassnode.com/v1/metrics/indicators/{metric}"
    params = {'a': symbol, 's': start, 'i': interval, 'api_key': GLASSNODE_KEY}
    r = requests.get(url, params=params)
    r.raise_for_status()
    return pd.DataFrame(r.json())

#  CoinGlass Setup
COINGLASS_KEY = os.getenv("COINGLASS_API_KEY", "YOUR_COINGLASS_API_KEY")
HEADERS = {'CG-API-KEY': COINGLASS_KEY}
def fetch_coinglass(endpoint, **params):
    base = "https://open-api-v4.coinglass.com/api"
    url = f"{base}/{endpoint}"
    r = requests.get(url, headers=HEADERS, params=params)
    r.raise_for_status()
    return pd.DataFrame(r.json()['data'])

# Example fetch
df_mvrvz = fetch_glassnode("mvrv_z_score", start='2025-01-01')
df_funding = fetch_coinglass("funding_rates_history", symbol="BTC", interval="1d")
df_altseason = fetch_coinglass("altcoin_season_index_history", interval="1d")

print("MVRV-Z", df_mvrvz.head())
print("Funding Rates", df_funding.head())
print("Alt Season Index", df_altseason.head())


df_mvrvz['smoothed'] = df_mvrvz['value'].rolling(14, min_periods=1).mean()
df_funding['avg'] = df_funding['fundingRate'].rolling(7).mean()
df_altseason['smoothed'] = df_altseason['value'].rolling(10).mean()
