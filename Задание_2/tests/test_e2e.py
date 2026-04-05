@allure.feature("End-to-End сценарии")
class TestE2E:
    @allure.title("Полный цикл: создание -> получение -> статистика -> удаление")
    def test_full_lifecycle(self, api_client, valid_item_payload):
        # 1. Создание
        create_resp = api_client.create_item(valid_item_payload)
        assert create_resp.status_code == HTTPStatus.OK
        item_id = create_resp.json()["id"]
        # 2. Получение
        get_resp = api_client.get_item(item_id)
        assert get_resp.status_code == HTTPStatus.OK
        assert get_resp.json()[0]["id"] == item_id
        # 3. Статистика
        stat_resp = api_client.get_statistic(item_id)
        assert stat_resp.status_code == HTTPStatus.OK
        stats = stat_resp.json()
        assert isinstance(stats, list)
        # 4. Удаление
        del_resp = api_client.delete_item(item_id)
        assert del_resp.status_code == HTTPStatus.OK
        # 5. Проверка, что объявление удалено
        get_after = api_client.get_item(item_id)
        assert get_after.status_code == HTTPStatus.NOT_FOUND