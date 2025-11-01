class RllibAgent:
    def __init__(self, config):
        self.config = config
        self.agent = self.create_agent()

    def create_agent(self):
        from ray import rllib
        from ray.rllib.agents import ppo

        return ppo.PPOTrainer(config=self.config)

    def train(self, num_iterations):
        for i in range(num_iterations):
            result = self.agent.train()
            print(f"Iteration {i}: reward = {result['episode_reward_mean']}")

    def evaluate(self, num_episodes):
        total_reward = 0
        for _ in range(num_episodes):
            result = self.agent.evaluate()
            total_reward += result['episode_reward_mean']
        return total_reward / num_episodes

    def save(self, checkpoint_path):
        self.agent.save(checkpoint_path)

    def load(self, checkpoint_path):
        self.agent.restore(checkpoint_path)