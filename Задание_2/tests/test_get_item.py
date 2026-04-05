@allure.feature("Получение объявления по ID")
class TestGetItem:
    @allure.title("Позитивный тест: получение существующего объявления")
    def test_get_existing_item(self, api_client, valid_item_payload):
        create_resp = api_client.create_item(valid_item_payload)
        item_id = create_resp.json()["id"]
        get_resp = api_client.get_item(item_id)
        assert get_resp.status_code == HTTPStatus.OK
        item = get_resp.json()[0]  # API возвращает список с одним элементом
        assert item["id"] == item_id
        assert item["sellerId"] == valid_item_payload["sellerId"]
        assert item["name"] == valid_item_payload["name"]

    @allure.title("Негативный тест: несуществующий ID")
    def test_get_nonexistent_item(self, api_client):
        fake_id = "00000000-0000-0000-0000-000000000000"
        response = api_client.get_item(fake_id)
        assert response.status_code == HTTPStatus.NOT_FOUND

    @allure.title("Негативный тест: ID неверного формата")
    def test_get_item_invalid_id_format(self, api_client):
        response = api_client.get_item("abc")
        assert response.status_code == HTTPStatus.BAD_REQUEST