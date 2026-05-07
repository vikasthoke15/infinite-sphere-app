import streamlit as st
import ccxt
import pandas as pd

st.set_page_config(page_title="Infinite Sphere", layout="centered")

st.title("INFINITE SPHERE")
st.caption("AI Market Pulse Dashboard")

def fetch_market_data(symbol):
    try:
        ex = ccxt.binance()
        ohlcv = ex.fetch_ohlcv(symbol, timeframe='1h', limit=50)
        df = pd.DataFrame(ohlcv, columns=['ts', 'o', 'h', 'l', 'c', 'v'])
        price = df['c'].iloc[-1]
        ema = df['c'].ewm(span=20).mean().iloc[-1]
        return price, ema
    except:
        return None, None

pairs = ['BTC/USDT', 'ETH/USDT', 'BNB/USDT', 'SOL/USDT']

for p in pairs:
    price, ema = fetch_market_data(p)
    if price:
        if price > ema:
            st.success(f"**{p}**: {price:.2f} (Trend: BUY 📈)")
        else:
            st.error(f"**{p}**: {price:.2f} (Trend: SELL 📉)")

if st.button('🔄 REFRESH LIVE DATA', use_container_width=True):
    st.rerun()
    st.rerun()
