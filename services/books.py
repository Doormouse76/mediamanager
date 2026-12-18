from django.conf import settings
from .client import GoogleBooksClient


class GoogleBooksService:

    def __init__(self):
        api_key = settings.GOOGLE_BOOKS_API_KEY

        if not api_key:
            raise ValueError("Google Books API-Key fehlt!")

        self.client = GoogleBooksClient(api_key)

    def search(self, query):
        return self.client.request(
            "volumes",
            {
                "q": query,
                "maxResults": 10
            }
        )

    def get_book(self, volume_id):
        return self.client.request(
            f"volumes/{volume_id}"
        )