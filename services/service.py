import requests
from config import BASE_URL, REQUEST_TIMEOUT

class APIService:

    @staticmethod
    def get_json(endpoint):
        response = requests.get(
            BASE_URL + endpoint,
            timeout=REQUEST_TIMEOUT
        )
        response.raise_for_status()
        return response.json()
