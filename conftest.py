import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options


@pytest.fixture
def driver():
    # настраиваем и запускаем Firefox
    options = Options()
    driver = webdriver.Firefox(options=options)
    driver.maximize_window()
    # отдаём драйвер тесту
    yield driver
    # после теста закрываем браузер
    driver.quit()
