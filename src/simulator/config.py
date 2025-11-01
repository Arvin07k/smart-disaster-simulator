class Config:
    def __init__(self):
        self.environment = {
            "num_agents": 5,
            "disaster_types": ["earthquake", "flood", "fire"],
            "resource_limits": {
                "ambulances": 10,
                "food": 1000,
                "rescue_teams": 5
            },
            "mapbox_token": "YOUR_MAPBOX_ACCESS_TOKEN"
        }
        
        self.agent = {
            "learning_rate": 0.001,
            "gamma": 0.99,
            "epsilon": 0.1,
            "training_steps": 10000
        }
        
        self.simulation = {
            "time_steps": 100,
            "report_interval": 10
        }