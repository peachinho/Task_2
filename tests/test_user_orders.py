import allure
import requests

from stellar import AUTH_ERROR, ORDERS_URL, TIMEOUT


@allure.feature("Заказы пользователя")
class TestUserOrders:
    @allure.title("Пользователь видит свой заказ")
    def test_get_user_orders_with_authorization(self, registered_user, user_order, ingredient_ids):
        _, headers = registered_user
        response = requests.get(ORDERS_URL, headers=headers, timeout=TIMEOUT)

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert [(order["number"], order["ingredients"]) for order in body["orders"]] == [
            (user_order, ingredient_ids)
        ]

    @allure.title("Список заказов без авторизации")
    def test_get_user_orders_without_authorization(self):
        response = requests.get(ORDERS_URL, timeout=TIMEOUT)

        assert response.status_code == 401
        assert response.json() == AUTH_ERROR
