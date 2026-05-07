import streamlit as st
import ccxt
import pandas as pd

# Mobile optimization
st.set_page_config(page_title="Infinite Sphere", layout="centered")

st.markdown("<h1 style='text-align: center; color: #00f2ff;'>INFINITE SPHERE</h1>", unsafe_content_rule=True)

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
        color = "#00ff88" if price > ema else "#ff4b4b"
        signal = "BUY" if price > ema else "SELL"
        st.markdown(f"""
        <div style="background-color: #1e1e1e; padding: 15px; border-radius: 12px; border-left: 5px solid {color}; margin-bottom: 10px;">
            <h3 style="margin: 0; color: white; font-size: 18px;">{p}</h3>
            <h2 style="margin: 5px 0; color: {color}; font-size: 24px;">{price:.2f}</h2>
            <p style="margin: 0; color: gray;">Trend: <b>{signal}</b></p>
        </div>
        """, unsafe_content_rule=True)

if st.button('🔄 REFRESH LIVE DATA', use_container_width=True):
    st.rerun()
