import yfinance as yf
import pandas as pd
import numpy as np

# Computes 60 day log returns (momentum) from adjusted close prices. Works with stock data of any length.
# Parameters: stock ticker
# Return: log returns df
def load_returns_mom(stock_data):
    return np.log(stock_data['Adj Close']/stock_data['Adj Close'].shift(60)).rename("momentum")

