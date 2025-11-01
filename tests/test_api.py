from flask import Flask, jsonify
import unittest

class TestAPI(unittest.TestCase):
    def setUp(self):
        self.app = Flask(__name__)
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    def test_get_simulation_status(self):
        response = self.client.get('/api/simulation/status')
        self.assertEqual(response.status_code, 200)
        self.assertIn('status', response.get_json())

    def test_start_simulation(self):
        response = self.client.post('/api/simulation/start')
        self.assertEqual(response.status_code, 200)
        self.assertIn('message', response.get_json())

    def test_stop_simulation(self):
        response = self.client.post('/api/simulation/stop')
        self.assertEqual(response.status_code, 200)
        self.assertIn('message', response.get_json())

if __name__ == '__main__':
    unittest.main()