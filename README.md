# Автотесты для учебного сервиса «Яндекс Самокат»

Учебный проект: автоматизация тестирования сервиса заказа самокатов
qa-scooter.praktikum-services.ru.

## Стек

- Python 3.9+
- Selenium WebDriver
- pytest
- allure-pytest (отчёты Allure)

## Структура проекта

- `tests/` — тесты:
  - `test_faq.py` — проверка аккордеона «Вопросы о важном» (8 вопросов, параметризованный тест);
  - `test_order.py` — позитивный сценарий заказа самоката с двух точек входа (верхняя и нижняя кнопка «Заказать»), включая проверку переходов по логотипам;
  - `test_smoke.py` — смоук-проверка открытия формы заказа;
- `pages/` — Page Object Model: `base_page.py` (базовые действия с ожиданиями), `main_page.py` (локаторы и шаги главной страницы);
- `data.py` — тестовые данные;
- `conftest.py` — фикстура запуска и закрытия браузера.

## Запуск

Установка зависимостей:

```bash
pip install -r requirements.txt
```

Запуск всех тестов:

```bash
pytest tests/ -v
```

Запуск с генерацией Allure-результатов:

```bash
pytest tests/ --alluredir=allure_results
```

Открытие Allure-отчёта:

```bash
allure serve allure_results
```
