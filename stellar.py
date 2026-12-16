from uuid import uuid4


BASE_URL = "https://qa-stellarburgers.education-services.ru/api"
REGISTER_URL = f"{BASE_URL}/auth/register"
LOGIN_URL = f"{BASE_URL}/auth/login"
USER_URL = f"{BASE_URL}/auth/user"
ORDERS_URL = f"{BASE_URL}/orders"
INGREDIENTS_URL = f"{BASE_URL}/ingredients"
TIMEOUT = 20

AUTH_ERROR = {"success": False, "message": "You should be authorised"}


def new_user():
    suffix = uuid4().hex
    return {
        "email": f"burger-{suffix}@example.org",
        "password": uuid4().hex,
        "name": f"Тестер {suffix[:8]}",
    }


def credentials(user):
    return {"email": user["email"], "password": user["password"]}
