from flask import Blueprint, request, jsonify
from simulator.envs.disaster_env import DisasterEnv
from simulator.agents.rllib_agent import RllibAgent

api = Blueprint('api', __name__)

# Initialize the disaster environment and agent
env = DisasterEnv()
agent = RllibAgent(env)

@api.route('/start_simulation', methods=['POST'])
def start_simulation():
    try:
        # Get parameters from the request
        params = request.json
        num_steps = params.get('num_steps', 100)
        
        # Run the simulation
        results = agent.run_simulation(num_steps)
        
        return jsonify({'status': 'success', 'results': results}), 200
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@api.route('/get_status', methods=['GET'])
def get_status():
    try:
        status = agent.get_status()
        return jsonify({'status': 'success', 'data': status}), 200
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500