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
    final_data = pd.concat(single_ticker_data, axis=1, sort=True)
    final_data=final_data.dropna()
    return final_data

def returns_table(ticker_symbols, raw):
    single_ticker_data = {}
    for ticker in ticker_symbols:
        prices = raw[ticker]['Adj Close'].dropna()
        returns =  np.log(prices.shift(-1)/prices)
        single_ticker_data[ticker]=returns.dropna()
    return pd.concat(single_ticker_data, axis=1)

def align_return_data(feature_data, return_data):
    shared_dates = feature_data.index.intersection(return_data.index)
    feature_data = feature_data.loc[shared_dates]
    return_data = return_data.loc[shared_dates]
    return feature_data, return_data


def complete_dataset(ticker_symbols, start_date, end_date):
    raw = stock_data(ticker_symbols, start_date, end_date)
    features, returns = align_return_data(final_df_creation(ticker_symbols, raw), returns_table(ticker_symbols, raw))
    assert features.index.equals(returns.index)
    return features, returns

