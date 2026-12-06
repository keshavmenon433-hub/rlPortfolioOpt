from stable_baselines3 import PPO
from stable_baselines3.common.callbacks import EvalCallback

def train(save_dir, train_env, val_env, total_time_steps, seed):
    eval_callback = EvalCallback(eval_env = val_env, eval_freq=5000, n_eval_episodes = 1, deterministic = True, best_model_save_path = save_dir, log_path = save_dir, verbose = 1)
    model = PPO(policy = "MlpPolicy", env = train_env, verbose=1, gamma = 0.9, seed = seed)
    model.learn(total_timesteps = total_time_steps, callback= eval_callback, progress_bar = True)
    model.save(save_dir)
    return model


