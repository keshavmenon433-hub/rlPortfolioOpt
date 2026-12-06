import numpy as np
import pandas as pd
def split_data(features, returns, train_end, val_end):
    train_indexf = (features.index <= train_end)
    train_features = features[train_indexf]
    train_indexr = (returns.index <= train_end)
    train_returns = returns[train_indexr]
    
    val_indexf = (features.index >train_end) & (features.index<=val_end)
    val_features = features[val_indexf]
    val_indexr = (returns.index >train_end) & (returns.index<=val_end)
    val_returns = returns[val_indexr]

    test_indexf = (features.index >val_end)
    test_features = features[test_indexf]
    test_indexr = (returns.index >val_end)
    test_returns = returns.loc[test_indexr]

    return [train_features, train_returns], [val_features, val_returns], [test_features, test_returns]
def standardize(tf, vf, tef):
    mean_tf = tf.mean()
    std_tf = tf.std()
    
    tf=((tf-mean_tf)/std_tf).clip(lower=-5, upper = 5)
    vf=((vf-mean_tf)/std_tf).clip(lower=-5, upper = 5)
    tef=((tef-mean_tf)/std_tf).clip(lower=-5, upper = 5)
    return tf, vf, tef, mean_tf, std_tf