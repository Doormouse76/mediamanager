import requests


class GoogleBooksClient:

    BASE_URL = "https://www.googleapis.com/books/v1"

    def __init__(self, api_key):
        self.api_key = api_key

    def request(self, endpoint, params=None):
        params = dict(params or {})
        params["key"] = self.api_key

        response = requests.get(
            f"{self.BASE_URL}/{endpoint}",
            params=params,
            timeout=10
        )

        response.raise_for_status()
        return response.json()