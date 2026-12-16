import allure
import pytest
import requests

from stellar import LOGIN_URL, TIMEOUT, credentials, new_user


@allure.feature("Вход")
class TestLoginUser:
    @allure.title("Вход зарегистрированного пользователя")
    def test_login_existing_user(self, registered_user):
        user, _ = registered_user
        response = requests.post(LOGIN_URL, json=credentials(user), timeout=TIMEOUT)

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert body["user"] == {"email": user["email"], "name": user["name"]}
        assert body["accessToken"].startswith("Bearer ")
        assert body["refreshToken"]

    @allure.title("Вход с неверными данными ({param_id})")
    @pytest.mark.parametrize("fields", [
        pytest.param(("email",), id="email"),
        pytest.param(("password",), id="password"),
        pytest.param(("email", "password"), id="email и password"),
    ])
    def test_login_with_wrong_credentials(self, registered_user, fields):
        user, _ = registered_user
        login_data = credentials(user)
        other = new_user()
        login_data.update({field: other[field] for field in fields})
        response = requests.post(LOGIN_URL, json=login_data, timeout=TIMEOUT)

        assert response.status_code == 401
        assert response.json() == {"success": False, "message": "email or password are incorrect"}
