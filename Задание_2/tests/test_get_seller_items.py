@allure.feature("Получение объявлений продавца")
class TestGetSellerItems:
    @allure.title("Позитивный тест: продавец с несколькими объявлениями")
    def test_seller_with_items(self, api_client, unique_seller_id):
        # Создаём 2 объявления
        payload1 = {"sellerId": unique_seller_id, "name": "Item1", "price": 100}
        payload2 = {"sellerId": unique_seller_id, "name": "Item2", "price": 200}
        api_client.create_item(payload1)
        api_client.create_item(payload2)
        response = api_client.get_seller_items(unique_seller_id)
        assert response.status_code == HTTPStatus.OK
        items = response.json()
        assert len(items) >= 2
        for item in items:
            assert item["sellerId"] == unique_seller_id

    @allure.title("Граничный случай: продавец без объявлений")
    def test_seller_no_items(self, api_client, unique_seller_id):
        response = api_client.get_seller_items(unique_seller_id)
        # Ожидаем пустой массив или 404? По документации – 200 с пустым массивом
        assert response.status_code == HTTPStatus.OK
        assert response.json() == []