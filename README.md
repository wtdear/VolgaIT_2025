# Volga - Selenium + PyTest + Allure (Python) - Final

## Установка
```bash
python -m venv .venv
source .venv/bin/activate   # или .venv\Scripts\activate на Windows
pip install -r requirements.txt
```

## Запуск тестов
По умолчанию (Chrome headless):
```bash
pytest
```

Выбор браузера:
```bash
pytest --browser=firefox
```

## Allure отчёты
После запуска тестов (папка `reports/` будет заполнена):
```bash
allure serve reports/
```

## Структура
- pages/ - Page Objects
- tests/ - pytest tests
- utils/ - помощники (скриншоты)
- conftest.py - фикстуры и hook для скриншотов при падении
