# Contents of /smart-disaster-simulator/smart-disaster-simulator/src/examples/run_simulation.py

import gym
from simulator.envs.disaster_env import DisasterEnv
from simulator.agents.rllib_agent import RllibAgent
from simulator.config import Config

def run_simulation():
    # Initialize the environment
    env = DisasterEnv(config=Config())
    
    # Initialize the RL agent
    agent = RllibAgent(env)
    
    # Run a single episode
    state = env.reset()
    done = False
    total_reward = 0
    
    while not done:
        action = agent.select_action(state)
        next_state, reward, done, _ = env.step(action)
        agent.learn(state, action, reward, next_state, done)
        state = next_state
        total_reward += reward
    
    print(f'Total reward: {total_reward}')

if __name__ == "__main__":
    run_simulation()