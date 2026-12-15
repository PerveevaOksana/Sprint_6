import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
import data


class OrderPage(BasePage):
    # адрес страницы заказа
    URL = "https://qa-scooter.praktikum-services.ru/order"

    # заголовок первой формы заказа
    ORDER_FORM_TITLE = (By.XPATH, "//div[text()='Для кого самокат']")
    # локаторы формы «Для кого самокат»
    FIRST_NAME_FIELD = (By.XPATH, "//input[@placeholder='* Имя']")
    LAST_NAME_FIELD = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_FIELD = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_FIELD = (By.CLASS_NAME, "select-search__input")
    METRO_OPTION = (By.XPATH, "//li/button[contains(., '{station}')]")
    PHONE_FIELD = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")

    # заголовок второй формы заказа («Про аренду»)
    RENTAL_FORM_TITLE = (By.XPATH, "//div[text()='Про аренду']")
    # локаторы формы «Про аренду»
    RENTAL_DATE_FIELD = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENTAL_DURATION_DROPDOWN = (By.XPATH, "//div[@class='Dropdown-control']")
    # срок аренды ищем по видимому тексту пункта, а не по номеру
    RENTAL_OPTION = (By.XPATH, "//div[@class='Dropdown-option' and text()='{period}']")
    COLOR_CHECKBOX = (By.XPATH, "//input[@id='{color}']")
    COMMENT_FIELD = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    # кнопки «Заказать» и «Назад» лежат в контейнере Order_Buttons —
    # ищем по контейнеру и тексту, без порядкового номера
    ORDER_SUBMIT_BUTTON = (By.XPATH, "//div[contains(@class, 'Order_Buttons')]//button[text()='Заказать']")

    # попап подтверждения и финальное окно успеха
    CONFIRM_POPUP_TITLE = (By.XPATH, "//div[contains(text(), 'Хотите оформить заказ')]")
    # кнопку «Да» ищем по точному тексту с нормализацией пробелов
    CONFIRM_BUTTON = (By.XPATH, "//button[normalize-space()='Да']")
    # окно успеха ищем «всеядно»: любые слова «заказ» и «оформлен»
    # в любом регистре и в любой формулировке
    SUCCESS_HEADER = (
        By.XPATH,
        "//*[contains(translate(text(), 'АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ', 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'), 'заказ') "
        "and contains(translate(text(), 'АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ', 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'), 'оформлен')]"
    )
    # кнопка «Посмотреть статус» в окне успешного заказа
    STATUS_BUTTON = (By.XPATH, "//button[contains(., 'Посмотреть статус')]")

    @allure.step("Открываем страницу заказа")
    def open(self):
        self.open_page(self.URL)

    @allure.step("Проверяем, что открылась форма «Для кого самокат»")
    def order_form_is_open(self):
        return self.wait_for_element(self.ORDER_FORM_TITLE).is_displayed()

    @allure.step("Проверяем, что открылась форма «Про аренду»")
    def rental_form_is_open(self):
        return self.wait_for_element(self.RENTAL_FORM_TITLE).is_displayed()

    @allure.step("Заполняем форму «Для кого самокат»")
    def fill_personal_info(self, info):
        self.wait_for_element(self.FIRST_NAME_FIELD).send_keys(info["first_name"])
        self.wait_for_element(self.LAST_NAME_FIELD).send_keys(info["last_name"])
        self.wait_for_element(self.ADDRESS_FIELD).send_keys(info["address"])

        # выбираем станцию метро: кликаем по полю, вводим название
        # и кликаем по отфильтрованному пункту с нужным названием
        metro_input = self.wait_for_clickable(self.METRO_FIELD)
        metro_input.click()
        metro_input.clear()
        metro_input.send_keys(info["metro"])
        option_locator = (
            self.METRO_OPTION[0],
            self.METRO_OPTION[1].format(station=info["metro"]),
        )
        self.wait_for_clickable(option_locator, timeout=15).click()

        self.wait_for_element(self.PHONE_FIELD).send_keys(info["phone"])
        self.click_element(self.NEXT_BUTTON)

    @allure.step("Заполняем форму «Про аренду»")
    def fill_rental_info(self, rental):
        # заполняем дату и закрываем календарь, чтобы он не перекрывал форму
        date_field = self.wait_for_element(self.RENTAL_DATE_FIELD)
        date_field.send_keys(data.RENTAL_DATE)
        date_field.send_keys(Keys.ESCAPE)

        # выбираем срок аренды по его названию в списке
        self.click_element(self.RENTAL_DURATION_DROPDOWN)
        self.click_element(
            (self.RENTAL_OPTION[0], self.RENTAL_OPTION[1].format(period=rental["duration"]))
        )

        # выбираем цвет самоката по id чекбокса
        self.click_element(
            (self.COLOR_CHECKBOX[0], self.COLOR_CHECKBOX[1].format(color=rental["color"]))
        )

        self.wait_for_element(self.COMMENT_FIELD).send_keys(rental["comment"])

        # отправляем форму и ждём попап с вопросом
        self.click_element(self.ORDER_SUBMIT_BUTTON)
        self.wait_for_element(self.CONFIRM_POPUP_TITLE)

    @allure.step("Подтверждаем заказ")
    def confirm_order(self):
        # убеждаемся, что попап точно есть
        self.wait_for_element(self.CONFIRM_POPUP_TITLE, timeout=10)

        # ищем видимую кнопку «Да» и кликаем по ней
        confirm_button = self.find_visible_element(self.CONFIRM_BUTTON, timeout=5)
        confirm_button.click()

        # ждём окно успешного оформления
        self.wait_for_element(self.SUCCESS_HEADER, timeout=10)

    @allure.step("Проверяем, что заказ оформлен")
    def is_order_confirmed(self):
        return self.wait_for_element(self.SUCCESS_HEADER, timeout=10).is_displayed()

    @allure.step("Нажимаем «Посмотреть статус»")
    def open_order_status(self):
        self.click_element(self.STATUS_BUTTON)
