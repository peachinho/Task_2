import allure
import requests

from stellar import AUTH_ERROR, ORDERS_URL, TIMEOUT


@allure.feature("Создание заказа")
class TestCreateOrder:
    @allure.title("Заказ с ингредиентами и авторизацией")
    def test_create_order_with_ingredients(self, registered_user, ingredient_ids):
        user, headers = registered_user
        response = requests.post(
            ORDERS_URL, json={"ingredients": ingredient_ids}, headers=headers, timeout=TIMEOUT
        )

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        order = body["order"]
        assert isinstance(order["number"], int)
        assert order["owner"]["email"] == user["email"]
        assert [item["_id"] for item in order["ingredients"]] == ingredient_ids

    @allure.title("Заказ без авторизации")
    def test_create_order_without_authorization(self, ingredient_ids):
        response = requests.post(ORDERS_URL, json={"ingredients": ingredient_ids}, timeout=TIMEOUT)

        assert response.status_code == 401
        assert response.json() == AUTH_ERROR

    @allure.title("Заказ без ингредиентов")
    def test_create_order_without_ingredients(self, registered_user):
        _, headers = registered_user
        response = requests.post(ORDERS_URL, json={"ingredients": []}, headers=headers, timeout=TIMEOUT)

        assert response.status_code == 400
        assert response.json() == {"success": False, "message": "Ingredient ids must be provided"}

    @allure.title("Заказ с неверным хешем ингредиента")
    def test_create_order_with_invalid_ingredient(self, registered_user):
        _, headers = registered_user
        response = requests.post(
            ORDERS_URL, json={"ingredients": ["invalid-id"]}, headers=headers, timeout=TIMEOUT
        )

        assert response.status_code == 500
        assert "error" in response.text.lower()
