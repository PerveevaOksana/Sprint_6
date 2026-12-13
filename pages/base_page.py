from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    # ждём, что элемент появится и будет виден
    def wait_for_element(self, locator, timeout=5):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    # ждём, что элемент можно нажать
    def wait_for_clickable(self, locator, timeout=5):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    # кликаем только после того, как элемент стал кликабельным
    def click_element(self, locator, timeout=5):
        self.wait_for_clickable(locator, timeout).click()

    # скроллим страницу к элементу (нужно для элементов внизу)
    def scroll_to(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        return element
