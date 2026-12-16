import allure
import pytest

from stellar import new_user


@allure.feature("Регистрация")
class TestRegisterUser:
    @allure.title("Регистрация нового пользователя")
    def test_register_unique_user(self, register_user):
        user = new_user()
        response = register_user(user)

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert body["user"] == {"email": user["email"], "name": user["name"]}
        assert body["accessToken"].startswith("Bearer ")
        assert body["refreshToken"]

    @allure.title("Повторная регистрация возвращает ошибку")
    def test_register_existing_user(self, registered_user, register_user):
        user, _ = registered_user
        response = register_user(user)

        assert response.status_code == 403
        assert response.json() == {"success": False, "message": "User already exists"}

    @allure.title("Регистрация без поля {field}")
    @pytest.mark.parametrize("field", ["email", "password", "name"])
    def test_register_without_required_field(self, register_user, field):
        user = new_user()
        del user[field]
        response = register_user(user)

        assert response.status_code == 403
        assert response.json() == {
            "success": False,
            "message": "Email, password and name are required fields",
        }
