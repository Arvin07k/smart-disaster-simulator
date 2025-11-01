def evaluate_agent(agent, env, num_episodes=10):
    total_rewards = 0
    for episode in range(num_episodes):
        state = env.reset()
        done = False
        episode_reward = 0
        
        while not done:
            action = agent.predict(state)
            state, reward, done, _ = env.step(action)
            episode_reward += reward
        
        total_rewards += episode_reward
        print(f"Episode {episode + 1}: Reward = {episode_reward}")
    
    average_reward = total_rewards / num_episodes
    print(f"Average Reward over {num_episodes} episodes: {average_reward}")
    return average_reward

if __name__ == "__main__":
    from simulator.envs.disaster_env import DisasterEnv
    from simulator.agents.rllib_agent import RllibAgent

    env = DisasterEnv()
    agent = RllibAgent()

    evaluate_agent(agent, env)