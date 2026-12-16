import streamlit as st
from functions.plot import plot_history

ticker = st.sidebar.text_input(
    'Chose the ticker:', value = 'AAPL'
)

st.title(f'stock price from {ticker}')

fig = plot_history(ticker)
st.plotly_chart(fig)