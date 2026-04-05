import allure
import pytest
from http import HTTPStatus

@allure.feature("Создание объявления")
class TestCreateItem:
    @allure.title("Позитивный тест: создание объявления с валидными данными")
    def test_create_item_success(self, api_client, valid_item_payload):
        response = api_client.create_item(valid_item_payload)
        assert response.status_code == HTTPStatus.OK
        data = response.json()
        assert "id" in data
        assert data["sellerId"] == valid_item_payload["sellerId"]
        assert data["name"] == valid_item_payload["name"]
        assert data["price"] == valid_item_payload["price"]
        assert "createdAt" in data

    @allure.title("Негативный тест: отсутствует поле name")
    def test_create_item_missing_name(self, api_client, unique_seller_id):
        payload = {"sellerId": unique_seller_id, "price": 100}
        response = api_client.create_item(payload)
        assert response.status_code == HTTPStatus.BAD_REQUEST

    @allure.title("Негативный тест: price = 0")
    def test_create_item_price_zero(self, api_client, unique_seller_id):
        payload = {"sellerId": unique_seller_id, "name": "Test", "price": 0}
        response = api_client.create_item(payload)
        assert response.status_code == HTTPStatus.BAD_REQUEST

    @allure.title("Корнер-кейс: идемпотентность создания")
    def test_create_item_idempotency(self, api_client, valid_item_payload):
        resp1 = api_client.create_item(valid_item_payload)
        resp2 = api_client.create_item(valid_item_payload)
        assert resp1.status_code == HTTPStatus.OK
        assert resp2.status_code == HTTPStatus.OK
        id1 = resp1.json()["id"]
        id2 = resp2.json()["id"]
        assert id1 != id2
        # Оба объявления должны существовать
        get1 = api_client.get_item(id1)
        get2 = api_client.get_item(id2)
        assert get1.status_code == HTTPStatus.OK
        assert get2.status_code == HTTPStatus.OK