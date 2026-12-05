import yfinance as yf
import pandas as pd
import numpy as np

def load_vix(vix):
    return np.log(vix['Close']).ffill(limit=1).rename("vix")