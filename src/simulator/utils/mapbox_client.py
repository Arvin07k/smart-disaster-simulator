class MapboxClient:
    def __init__(self, access_token):
        self.access_token = access_token

    def get_map(self, coordinates, zoom=10):
        url = f"https://api.mapbox.com/styles/v1/mapbox/streets-v11/static/{coordinates},{zoom}/600x400?access_token={self.access_token}"
        response = requests.get(url)
        if response.status_code == 200:
            return response.content
        else:
            raise Exception("Error fetching map from Mapbox API")

    def get_directions(self, start, end):
        url = f"https://api.mapbox.com/directions/v5/mapbox/driving/{start};{end}?access_token={self.access_token}"
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception("Error fetching directions from Mapbox API")