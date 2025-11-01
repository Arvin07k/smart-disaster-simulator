from ray import tune
from ray.rllib.agents import ppo
from simulator.envs.disaster_env import DisasterEnv
from simulator.agents.rllib_agent import RllibAgent
import os

def train_agent(num_episodes=1000, checkpoint_dir=None):
    config = {
        "env": DisasterEnv,
        "num_workers": 1,
        "framework": "torch",
        "log_level": "WARN",
        "train_batch_size": 4000,
        "sgd_minibatch_size": 128,
        "num_sgd_iter": 30,
        "lr": 0.0003,
        "gamma": 0.99,
        "model": {
            "fcnet_hiddens": [128, 128],
            "fcnet_activation": "relu",
        },
    }

    agent = ppo.PPOTrainer(config=config)

    for episode in range(num_episodes):
        result = agent.train()
        print(f"Episode {episode}: reward = {result['episode_reward_mean']}")

        if checkpoint_dir and episode % 100 == 0:
            checkpoint = agent.save(checkpoint_dir)
            print(f"Checkpoint saved at {checkpoint}")

if __name__ == "__main__":
    checkpoint_dir = os.getenv("CHECKPOINT_DIR", "./checkpoints")
    os.makedirs(checkpoint_dir, exist_ok=True)
    train_agent(checkpoint_dir=checkpoint_dir)