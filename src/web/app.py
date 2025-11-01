from flask import Flask, jsonify, request
from simulator.envs.disaster_env import DisasterEnv
from simulator.agents.rllib_agent import RllibAgent

app = Flask(__name__)

# Initialize the disaster environment and agent
env = DisasterEnv()
agent = RllibAgent(env)

@app.route('/')
def index():
    return app.send_static_file('index.html')

@app.route('/api/start_simulation', methods=['POST'])
def start_simulation():
    data = request.json
    # Start the simulation with provided parameters
    result = agent.run_simulation(data)
    return jsonify(result)

@app.route('/api/get_status', methods=['GET'])
def get_status():
    # Get the current status of the simulation
    status = agent.get_status()
    return jsonify(status)

if __name__ == '__main__':
    app.run(debug=True)