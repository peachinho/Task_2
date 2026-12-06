import pytest
import requests

from stellar import INGREDIENTS_URL, ORDERS_URL, REGISTER_URL, TIMEOUT, USER_URL, new_user


@pytest.fixture
def register_user():
    tokens = []

    def register(data):
        response = requests.post(REGISTER_URL, json=data, timeout=TIMEOUT)
        if response.ok:
            tokens.append(response.json()["accessToken"])
        return response

    yield register

    for token in tokens:
        deleted = requests.delete(USER_URL, headers={"Authorization": token}, timeout=TIMEOUT)
        deleted.raise_for_status()


@pytest.fixture
def registered_user(register_user):
    user = new_user()
    response = register_user(user)
    response.raise_for_status()
    return user, {"Authorization": response.json()["accessToken"]}


@pytest.fixture(scope="session")
def ingredient_ids():
    response = requests.get(INGREDIENTS_URL, timeout=TIMEOUT)
    response.raise_for_status()
    items = response.json()["data"]
    bun = next(item["_id"] for item in items if item["type"] == "bun")
    filling = next(item["_id"] for item in items if item["type"] == "main")
    return [bun, filling]


@pytest.fixture
def user_order(registered_user, ingredient_ids):
    _, headers = registered_user
    response = requests.post(
        ORDERS_URL, headers=headers, json={"ingredients": ingredient_ids}, timeout=TIMEOUT
    )
    response.raise_for_status()
    return response.json()["order"]["number"]
