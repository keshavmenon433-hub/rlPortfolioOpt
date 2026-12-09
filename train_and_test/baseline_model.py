import numpy as np
import pandas as pd

def calculate_baseline_returns(returns):
    simple_returns = np.exp(returns) - 1
    total_returns = np.sum(simple_returns*(1/(simple_returns.shape[1])), axis=1)
    return total_returns
