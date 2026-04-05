import pytest
import requests
import random
from faker import Faker

fake = Faker()
BASE_URL = "https://qa-internship.avito.com"

@pytest.fixture(scope="session")
def api_client():
    class ApiClient:
        def __init__(self, base_url):
            self.base_url = base_url
            self.session = requests.Session()
            self.session.headers.update({"Accept": "application/json", "Content-Type": "application/json"})

        def create_item(self, payload):
            return self.session.post(f"{self.base_url}/api/1/item", json=payload)

        def get_item(self, item_id):
            return self.session.get(f"{self.base_url}/api/1/item/{item_id}")

        def get_seller_items(self, seller_id):
            return self.session.get(f"{self.base_url}/api/1/{seller_id}/item")

        def get_statistic(self, item_id):
            return self.session.get(f"{self.base_url}/api/2/statistic/{item_id}")

        def delete_item(self, item_id):
            return self.session.delete(f"{self.base_url}/api/2/item/{item_id}")

    return ApiClient(BASE_URL)

@pytest.fixture
def unique_seller_id():
    """Генерирует уникальный sellerId в диапазоне 111111-999999"""
    return random.randint(111111, 999999)

@pytest.fixture
def valid_item_payload(unique_seller_id):
    return {
        "sellerId": unique_seller_id,
        "name": fake.catch_phrase(),
        "price": random.randint(1, 1000000)
    }