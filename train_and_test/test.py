import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os
from stable_baselines3 import PPO


def run_model(model, env, dates):
    observation, information = env.reset()
    truncated=False
    all_info = []
    while(truncated==False):
        action, state = model.predict(observation, deterministic = True)
        observation, reward, terminated, truncated, information = env.step(action)
        all_info.append(information)
    info_df = pd.DataFrame(all_info)
    info_df["Dates"]=dates[(info_df["step"]-1)]
    info_df["net_daily_return"] = (1+info_df["portfolio_returns"])*(1-info_df["turnover_costs"])-1
    return info_df
def portfolio_growth_10k(agent_info, baseline_returns, save_dir):
    growth_scalar_agent = agent_info["net_daily_return"]+1
    growth_scalar_agent.iloc[0]*=10000
    port_growth_agent = growth_scalar_agent.cumprod()

    growth_scalar_baseline = baseline_returns+1
    growth_scalar_baseline.iloc[0]*=10000
    port_growth_baseline = growth_scalar_baseline.cumprod()

    fig, ax = plt.subplots(figsize=(10, 5))
    x= agent_info.index
    ax.plot(x, port_growth_agent, color = "orange", linestyle = "-", label = "agent")
    ax.plot(x, port_growth_baseline, color = "purple", linestyle = "-", label = "baseline")

    plt.xlabel("Date")
    plt.ylabel("Portfolio Value($)")
    plt.title("DRL Agent Portfolio vs. Even-Weight Baseline Portfolio")
    plt.grid(True)
    ax.legend()

    os.makedirs(save_dir, exist_ok=True)
    fig.savefig(os.path.join(save_dir, "growth_10k.png"), dpi=150, bbox_inches="tight")
    plt.close(fig)

    plt.show





    


    






    
