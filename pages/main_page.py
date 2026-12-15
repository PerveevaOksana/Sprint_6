import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class MainPage(BasePage):
    # адрес учебного сервиса
    URL = "https://qa-scooter.praktikum-services.ru/"

    # кнопка «Заказать» в шапке: ищем внутри блока навигации, а не по номеру
    ORDER_BUTTON = (By.XPATH, "//div[contains(@class, 'Header_Nav')]//button[text()='Заказать']")
    # кнопка «Заказать» внизу страницы: у неё свой контейнер Home_FinishButton
    ORDER_BUTTON_BOTTOM = (By.XPATH, "//div[contains(@class, 'Home_FinishButton')]//button[text()='Заказать']")
    # точки входа в заказ: по названию выбираем нужную кнопку
    ENTRY_POINTS = {
        "header": ORDER_BUTTON,
        "bottom": ORDER_BUTTON_BOTTOM,
    }
    # кнопка согласия с cookie-баннером
    COOKIE_ACCEPT_BUTTON = (By.ID, "rcc-confirm-button")
    # заголовок раздела с вопросами
    FAQ_SECTION_TITLE = (By.XPATH, "//div[text()='Вопросы о важном']")
    # вопрос и ответ в аккордеоне, номер подставляем через {index}
    FAQ_QUESTION = (By.ID, "accordion__heading-{index}")
    FAQ_ANSWER = (By.ID, "accordion__panel-{index}")
    # логотипы в шапке: ищем по началу имени класса — хеш-суффикс
    # у классов может отличаться на разных страницах
    SAMOKAT_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoScooter')]")
    YANDEX_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoYandex')]")

    @allure.step("Открываем главную страницу")
    def open(self):
        self.open_page(self.URL)
        # закрываем cookie-баннер, чтобы он не перекрывал кнопки
        self.accept_cookies()

    @allure.step("Соглашаемся с cookie")
    def accept_cookies(self):
        self.click_element(self.COOKIE_ACCEPT_BUTTON)

    @allure.step("Нажимаем кнопку «Заказать» (точка входа: {entry_point})")
    def click_order_button(self, entry_point="header"):
        # локатор для точки входа хранится в странице, а не приходит из теста
        self.click_element(self.ENTRY_POINTS[entry_point])

    @allure.step("Прокручиваем страницу до раздела «Вопросы о важном»")
    def scroll_to_faq_section(self):
        self.scroll_to(self.FAQ_SECTION_TITLE)
        self.wait_for_element(self.FAQ_SECTION_TITLE)

    @allure.step("Нажимаем на вопрос {index}")
    def click_question(self, index):
        self.click_element(
            (self.FAQ_QUESTION[0], self.FAQ_QUESTION[1].format(index=index))
        )

    @allure.step("Проверяем, что ответ на вопрос {index} виден")
    def is_answer_visible(self, index):
        return self.wait_for_element(
            (self.FAQ_ANSWER[0], self.FAQ_ANSWER[1].format(index=index))
        ).is_displayed()

    @allure.step("Получаем текст ответа на вопрос {index}")
    def get_answer_text(self, index):
        element = self.wait_for_element(
            (self.FAQ_ANSWER[0], self.FAQ_ANSWER[1].format(index=index))
        )
        return element.text.strip()

    @allure.step("Проверяем, что мы на главной странице «Самоката»")
    def is_main_page_open(self):
        # ждём заголовок FAQ: он есть только на главной
        self.wait_for_element(self.FAQ_SECTION_TITLE)
        # и сверяем адрес: страница заказа тоже содержит домен,
        # поэтому сравниваем URL целиком, а не по вхождению
        return self.get_current_url().rstrip("/") == self.URL.rstrip("/")

    @allure.step("Нажимаем на логотип «Самоката»")
    def click_samokat_logo(self):
        self.click_element(self.SAMOKAT_LOGO)

    @allure.step("Нажимаем на логотип Яндекса")
    def click_yandex_logo(self):
        self.click_element(self.YANDEX_LOGO)
