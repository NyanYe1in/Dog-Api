from PIL import Image, ImageTk
from io import BytesIO
from services.service import APIService
from config import *
import requests

class DogModel:
    def __init__(self):
        self.cache = {}

    def fetch_breeds(self):
        data = APIService.get_json(BREEDS_ENDPOINT)["message"]
        return sorted([b.title() for b in data.keys()])

    def fetch_random(self):
        return self._fetch_image(RANDOM_ENDPOINT)

    def fetch_by_breed(self, breed):
        breed_api = breed.lower().replace(" ", "-")
        endpoint = BREED_IMAGE_ENDPOINT.format(breed=breed_api)
        return self._fetch_image(endpoint, breed)

    def _fetch_image(self, endpoint, breed_name=None):
        
        data = APIService.get_json(endpoint)
        image_url = data["message"]

        if image_url in self.cache:
            return breed_name, self.cache[image_url]

        img_response = requests.get(image_url, timeout=REQUEST_TIMEOUT)
        img_response.raise_for_status()

        image = Image.open(BytesIO(img_response.content))
        image = image.resize(IMAGE_SIZE)
        photo = ImageTk.PhotoImage(image)

        if not breed_name:
            breed_raw = image_url.split("/breeds/")[1].split("/")[0]
            breed_name = breed_raw.title().replace("-", " ")

        return breed_name, photo
