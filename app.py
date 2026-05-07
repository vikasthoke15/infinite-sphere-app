import streamlit as st
import pandas as pd
import yfinance as yf
import plotly.graph_objects as go
from datetime import datetime

# 1. Professional Page Config
st.set_page_config(page_title="Infinite Sphere AI", layout="wide")

# 2. CSS to Hide GitHub Icon, Footer and Header (Professional Look)
hide_style = """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stAppDeployButton {display:none;}
    [data-testid="stHeader"] {background: rgba(0,0,0,0);}
    .main {background-color: #0e1117;}
    </style>
    """
st.markdown(hide_style, unsafe_allow_html=True)

# 3. App Header
st.title("🌐 INFINITE SPHERE")
st.caption("AI Market Pulse Dashboard - Real-Time Analysis")

# 4. Sidebar for Settings
st.sidebar.header("Control Panel")
symbol = st.sidebar.selectbox("Select Asset", ("BTC-USD", "ETH-USD", "SOL-USD", "BNB-USD"))
timeframe = st.sidebar.selectbox("Timeframe", ("1m", "5m", "15m", "1h", "1d"))

# 5. Fetch Data Function
def get_data(ticker, period):
    data = yf.download(ticker, period="1d", interval=period)
    return data

# 6. Main Logic
try:
    df = get_data(symbol, timeframe)
    
    if not df.empty:
        # Latest Price Metrics
        last_price = df['Close'].iloc[-1]
        prev_price = df['Close'].iloc[-2]
        change = last_price - prev_price
        
        col1, col2, col3 = st.columns(3)
        col1.metric(f"Live {symbol}", f"${last_price:,.2f}", f"{change:+.2f}")
        
        # 7. Professional Charting
        fig = go.Figure(data=[go.Candlestick(
            x=df.index,
            open=df['Open'],
            high=df['High'],
            low=df['Low'],
            close=df['Close'],
            name='Market Data'
        )])
        
        fig.update_layout(
            template="plotly_dark",
            xaxis_rangeslider_visible=False,
            margin=dict(l=10, r=10, t=10, b=10),
            height=450
        )
        st.plotly_chart(fig, use_container_width=True)

        # 8. Simple AI Signal Logic
        st.subheader("🤖 AI Analysis Signal")
        if last_price > df['Close'].rolling(window=5).mean().iloc[-1]:
            st.success("BULLISH SIGNAL: Market Trend is Upward")
        else:
            st.warning("BEARISH SIGNAL: Market Trend is Downward")

    else:
        st.error("Market data fetch nahi ho raha. Refresh karein.")

except Exception as e:
    st.info("🔄 Waiting for Live Stream... Refresh click karein.")

# 9. Manual Refresh Button
if st.button("🔄 REFRESH LIVE DATA"):
    st.rerun()
