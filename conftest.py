import allure
import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options as FirefoxOptions


@pytest.fixture
def driver():
    # по заданию спринта тесты выполняются в Mozilla Firefox
    options = FirefoxOptions()
    driver = webdriver.Firefox(options=options)

    driver.maximize_window()

    yield driver

    # снимок экрана в конце каждого теста — в отчёт Allure
    allure.attach(
        driver.get_screenshot_as_png(),
        name="screenshot",
        attachment_type=allure.attachment_type.PNG,
    )
    driver.quit()
