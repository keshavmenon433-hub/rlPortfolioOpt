import yfinance as yf
import pandas as pd
import numpy as np
from .EMA import EMA_return
from .MACD import MACD_Calc
from .vol import return_ticker_vol
from .momentum import load_returns_mom
from .vix import load_vix

def stock_data(ticker_symbols, start_date, end_date):
    raw_data = yf.download(tickers = ticker_symbols+["^VIX"], start=start_date, end = end_date, auto_adjust = False, group_by="ticker")
    return raw_data

def final_df_creation(ticker_symbols, raw):
    single_ticker_data = {}
    for ticker in ticker_symbols:
        df = raw[ticker].dropna(subset="Adj Close")
        single_ticker_data[ticker] = pd.concat([EMA_return(df), MACD_Calc(df), return_ticker_vol(df), load_returns_mom(df)], axis = 1)
    single_ticker_data["^VIX"] = load_vix(raw["^VIX"])
    final_data = pd.concat(single_ticker_data, axis=1)
    final_data=final_data.dropna()
    return final_data