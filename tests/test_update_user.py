import allure
import pytest
import requests

from stellar import AUTH_ERROR, LOGIN_URL, TIMEOUT, USER_URL, credentials, new_user


@allure.feature("Изменение профиля")
class TestUpdateUser:
    @allure.title("Изменение поля {field} с авторизацией")
    @pytest.mark.parametrize("field", ["email", "name", "password"])
    def test_update_field_with_authorization(self, registered_user, field):
        user, headers = registered_user
        change = {field: new_user()[field]}
        updated = {**user, **change}
        profile = {"email": updated["email"], "name": updated["name"]}
        response = requests.patch(USER_URL, json=change, headers=headers, timeout=TIMEOUT)

        assert response.status_code == 200
        assert response.json() == {"success": True, "user": profile}
        login = requests.post(LOGIN_URL, json=credentials(updated), timeout=TIMEOUT)
        assert login.status_code == 200
        assert login.json()["user"] == profile

    @allure.title("Изменение поля {field} без авторизации")
    @pytest.mark.parametrize("field", ["email", "name", "password"])
    def test_update_field_without_authorization(self, field):
        change = {field: new_user()[field]}
        response = requests.patch(USER_URL, json=change, timeout=TIMEOUT)

        assert response.status_code == 401
        assert response.json() == AUTH_ERROR
