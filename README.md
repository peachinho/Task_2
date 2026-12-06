# Stellar Burgers — тесты API

Проверяю регистрацию, вход, изменение профиля, создание заказа и список заказов пользователя.

```bash
pip install -r requirements.txt
pytest --alluredir=allure-results --clean-alluredir
allure generate allure-results --single-file --clean -o allure-report
```

[Отчёт Allure](allure-report/index.html) можно открыть в браузере.

