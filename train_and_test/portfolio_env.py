import gymnasium as gym
import numpy as np
import pandas as pd
from gymnasium import spaces

class PortfolioEnv(gym.Env):
    metadata = {'render_modes': ['human']}
    def __init__(self, features, returns, cost_pct=0.001, softmax_scale=5):
        super().__init__()
        self.features = features.to_numpy()
        self.returns = returns.to_numpy()
        self.softmax_scale=softmax_scale
        self.cost_pct = cost_pct

        self.simple_returns = np.exp(self.returns) - 1

        self.features_per_step = features.shape[1]

        self.action_space = spaces.Box(low=-1, high=1, shape=(self.returns.shape[1],), dtype = np.float32)
        self.observation_space = spaces.Box(low=-np.inf, high=np.inf, shape=(self.features_per_step + self.returns.shape[1],), dtype=np.float32)

        self.current_step = 0
        self.weights = np.zeros(self.returns.shape[1])
    
    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        self.current_step=0
        self.weights = np.zeros(self.returns.shape[1])
        self.turnover_costs = 0.0
        self.total_returns = 0.0
        self.chosen_weights = np.zeros(self.returns.shape[1])
        

        observation = self.get_obs()
        information = self.get_info()

        return observation, information
    
    def step(self, action):
        self.chosen_weights = np.exp(action*self.softmax_scale) / np.sum(np.exp(action*self.softmax_scale))
        current_weights = self.weights
        turnover = np.sum(np.abs(self.chosen_weights-current_weights))
        self.turnover_costs = turnover*self.cost_pct

        
        
        self.total_returns = np.sum(self.simple_returns[self.current_step]*self.chosen_weights)
        reward = np.log(1+self.total_returns) + np.log(1-self.turnover_costs)
        drifted_weights = self.chosen_weights*(1+self.simple_returns[self.current_step])/(1+self.total_returns)
        self.weights = drifted_weights
        self.current_step+=1

        terminated = False
        truncated = self.current_step >= (self.features.shape[0] - 1)

        observation = self.get_obs()
        information = self.get_info()
        return observation, reward, terminated, truncated, information
    
    def get_obs(self):
        features_and_weights = np.concatenate([self.features[self.current_step], self.weights])
        return features_and_weights.astype(np.float32)
    
    def get_info(self):
        return {"step": self.current_step, "weights": self.weights, "portfolio_returns": self.total_returns, "turnover_costs": self.turnover_costs, "chosen_weights": self.chosen_weights}
    
    def render(self, mode="human"):
        pass
    




        

        










