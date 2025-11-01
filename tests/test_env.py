from simulator.envs.disaster_env import DisasterEnv
import unittest

class TestDisasterEnv(unittest.TestCase):

    def setUp(self):
        self.env = DisasterEnv()

    def test_initial_state(self):
        state = self.env.reset()
        self.assertIsNotNone(state)

    def test_step_function(self):
        action = self.env.action_space.sample()
        state, reward, done, info = self.env.step(action)
        self.assertIsNotNone(state)
        self.assertIsInstance(reward, float)
        self.assertIsInstance(done, bool)
        self.assertIsInstance(info, dict)

    def test_render_function(self):
        self.env.render()

    def tearDown(self):
        self.env.close()

if __name__ == '__main__':
    unittest.main()