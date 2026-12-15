import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import TimeoutException


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Открываем страницу по адресу: {url}')
    def open_page(self, url):
        self.driver.get(url)

    @allure.step('Получаем адрес текущей страницы')
    def get_current_url(self):
        return self.driver.current_url

    @allure.step('Ждём, что элемент появится и будет виден')
    def wait_for_element(self, locator, timeout=5):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step('Ждём, что элемент можно нажать')
    def wait_for_clickable(self, locator, timeout=5):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    @allure.step('Кликаем по элементу')
    def click_element(self, locator, timeout=5):
        self.wait_for_clickable(locator, timeout).click()

    @allure.step('Скроллим страницу к элементу')
    def scroll_to(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        return element

    @allure.step('Ищем видимый элемент среди дублирующихся на странице')
    def find_visible_element(self, locator, timeout=10):
        # вёрстка сервиса продублирована, а элементы появляются с задержкой.
        # Своё условие для WebDriverWait: опрашиваем страницу, пока
        # не найдётся видимая копия, без ручных пауз через time.sleep
        def get_last_visible(driver):
            elements = driver.find_elements(*locator)
            visible = [element for element in elements if element.is_displayed()]
            if visible:
                # если видимых несколько, берём последнюю в DOM —
                # первая копия в этом сервисе не интерактивна
                return visible[-1]
            return False

        return WebDriverWait(self.driver, timeout).until(
            get_last_visible,
            message=f"Видимых элементов не нашлось: {locator}",
        )

    @allure.step('Ждём появления нового окна и переключаемся на него')
    def switch_to_new_window(self, original_window):
        WebDriverWait(self.driver, 5).until(EC.number_of_windows_to_be(2))
        for window in self.driver.window_handles:
            if window != original_window:
                self.driver.switch_to.window(window)
                break

    @allure.step('Запоминаем адрес текущего окна')
    def get_current_window(self):
        return self.driver.current_window_handle

    @allure.step('Ждём, что в адресе страницы появится: {text}')
    def wait_for_url_contains(self, text, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.url_contains(text)
        )

    @allure.step('Делаем снимок экрана и прикрепляем его к отчёту')
    def take_screenshot(self):
        allure.attach(
            self.driver.get_screenshot_as_png(),
            name='screenshot',
            attachment_type=allure.attachment_type.PNG
        )
