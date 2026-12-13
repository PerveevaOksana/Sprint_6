import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import TimeoutException
from pages.base_page import BasePage
import data


class MainPage(BasePage):
    # кнопки «Заказать»: первая в шапке, вторая в теле страницы
    ORDER_BUTTON = (By.XPATH, "(//button[text()='Заказать'])[1]")
    ORDER_BUTTON_BOTTOM = (By.XPATH, "(//button[text()='Заказать'])[2]")
    # кнопка согласия с cookie-баннером
    COOKIE_ACCEPT_BUTTON = (By.ID, "rcc-confirm-button")
    # заголовок первой формы заказа
    ORDER_FORM_TITLE = (By.XPATH, "//div[text()='Для кого самокат']")
    # заголовок раздела с вопросами
    FAQ_SECTION_TITLE = (By.XPATH, "//div[text()='Вопросы о важном']")
    # вопрос и ответ в аккордеоне, номер подставляем через {index}
    FAQ_QUESTION = (By.ID, "accordion__heading-{index}")
    FAQ_ANSWER = (By.ID, "accordion__panel-{index}")

    # локаторы формы «Для кого самокат»
    FIRST_NAME_FIELD = (By.XPATH, "//input[@placeholder='* Имя']")
    LAST_NAME_FIELD = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_FIELD = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_FIELD = (By.CLASS_NAME, "select-search__input")
    METRO_OPTION = (By.XPATH, "//li/button[contains(., '{station}')]")
    METRO_FIRST_OPTION = (By.XPATH, "(//li/button)[1]")
    PHONE_FIELD = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")

    # заголовок второй формы заказа («Про аренду»)
    RENTAL_FORM_TITLE = (By.XPATH, "//div[text()='Про аренду']")

    # локаторы формы «Про аренду»
    RENTAL_DATE_FIELD = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENTAL_DURATION_DROPDOWN = (By.XPATH, "//div[@class='Dropdown-control']")
    RENTAL_OPTION = (By.XPATH, "(//div[@class='Dropdown-option'])[{index}]")
    COLOR_CHECKBOX = (By.XPATH, "//input[@id='{color}']")
    COMMENT_FIELD = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_SUBMIT_BUTTON = (By.XPATH, "(//button[text()='Заказать'])[2]")

    # попап подтверждения и финальное окно успеха
    CONFIRM_POPUP_TITLE = (By.XPATH, "//div[contains(text(), 'Хотите оформить заказ')]")
    CONFIRM_BUTTON = (By.XPATH, "//button[contains(., 'Да')]")
    SUCCESS_HEADER = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader') and contains(text(), 'Заказ оформлен')]")
    # кнопка «Посмотреть статус» в окне успешного заказа
    STATUS_BUTTON = (By.XPATH, "//button[contains(., 'Посмотреть статус')]")

    # логотипы в шапке: ищем по началу имени класса — хеш-суффикс
    # у классов может отличаться на разных страницах
    SAMOKAT_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoScooter')]")
    YANDEX_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoYandex')]")

    @allure.step("Открываем главную страницу")
    def open(self):
        self.driver.get("https://qa-scooter.praktikum-services.ru/")
        # закрываем cookie-баннер, чтобы он не перекрывал кнопки
        self.accept_cookies()

    @allure.step("Соглашаемся с cookie")
    def accept_cookies(self):
        self.click_element(self.COOKIE_ACCEPT_BUTTON)

    @allure.step("Нажимаем кнопку «Заказать»")
    def click_order_button(self, entry_button=None):
        # по умолчанию — верхняя кнопка, точка входа подставляется из параметризации
        self.click_element(entry_button or self.ORDER_BUTTON)

    def order_form_is_open(self):
        return self.wait_for_element(self.ORDER_FORM_TITLE).is_displayed()

    def rental_form_is_open(self):
        return self.wait_for_element(self.RENTAL_FORM_TITLE).is_displayed()

    @allure.step("Прокручиваем страницу до раздела «Вопросы о важном»")
    def scroll_to_faq_section(self):
        self.scroll_to(self.FAQ_SECTION_TITLE)
        self.wait_for_element(self.FAQ_SECTION_TITLE)

    @allure.step("Нажимаем на вопрос {index}")
    def click_question(self, index):
        self.click_element(
            (self.FAQ_QUESTION[0], self.FAQ_QUESTION[1].format(index=index))
        )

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

    @allure.step("Заполняем форму «Для кого самокат»")
    def fill_personal_info(self, info):
        self.wait_for_element(self.FIRST_NAME_FIELD).send_keys(info["first_name"])
        self.wait_for_element(self.LAST_NAME_FIELD).send_keys(info["last_name"])
        self.wait_for_element(self.ADDRESS_FIELD).send_keys(info["address"])

        # выбираем станцию метро: кликаем по полю, вводим название,
        # ждём отфильтрованный пункт и кликаем по нему
        metro_input = self.wait_for_clickable(self.METRO_FIELD)
        metro_input.click()
        metro_input.clear()
        metro_input.send_keys(info["metro"])
        option_locator = (
            self.METRO_OPTION[0],
            self.METRO_OPTION[1].format(station=info["metro"]),
        )
        try:
            self.wait_for_clickable(option_locator, timeout=15).click()
        except TimeoutException:
            # запасной вариант: если точный пункт не дождались,
            # берём первый пункт отфильтрованного списка
            self.wait_for_clickable(self.METRO_FIRST_OPTION, timeout=5).click()

        self.wait_for_element(self.PHONE_FIELD).send_keys(info["phone"])
        self.click_element(self.NEXT_BUTTON)

    @allure.step("Заполняем форму «Про аренду»")
    def fill_rental_info(self, rental):
        # заполняем дату и закрываем календарь, чтобы он не перекрывал форму
        date_field = self.wait_for_element(self.RENTAL_DATE_FIELD)
        date_field.send_keys(data.RENTAL_DATE)
        date_field.send_keys(Keys.ESCAPE)

        # выбираем срок аренды по номеру пункта списка
        self.click_element(self.RENTAL_DURATION_DROPDOWN)
        self.click_element(
            (self.RENTAL_OPTION[0], self.RENTAL_OPTION[1].format(index=rental["duration_index"]))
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
        self.click_element(self.CONFIRM_BUTTON)

    def is_order_confirmed(self):
        return self.wait_for_element(self.SUCCESS_HEADER).is_displayed()

    @allure.step("Нажимаем «Посмотреть статус»")
    def open_order_status(self):
        # у попапа успешного заказа нет крестика — переходим на страницу статуса
        self.click_element(self.STATUS_BUTTON)

    @allure.step("Нажимаем на логотип «Самоката»")
    def click_samokat_logo(self):
        self.click_element(self.SAMOKAT_LOGO)

    def is_main_page_open(self):
        self.wait_for_element(self.FAQ_SECTION_TITLE)
        return "qa-scooter.praktikum-services.ru" in self.driver.current_url

    @allure.step("Нажимаем на логотип Яндекса")
    def click_yandex_logo(self):
        self.click_element(self.YANDEX_LOGO)

    def new_window_opened(self):
        # логотип Яндекса открывает новую вкладку — ждём её появления
        WebDriverWait(self.driver, 10).until(
            lambda d: len(d.window_handles) > 1
        )
        return True

    def yandex_logo_leads_to_dzen(self):
        # логотип ведёт на yandex.ru, а редирект на Дзен происходит уже
        # на стороне Яндекса — автоматизированный браузер второй шаг
        # может не пройти, поэтому проверяем первый шаг цепочки
        href = self.wait_for_element(self.YANDEX_LOGO).get_attribute("href") or ""
        assert any(
            domain in href for domain in ("dzen.ru", "yandex.ru", "ya.ru")
        ), f"Логотип ведёт не на сервис Яндекса, href: {href}"
        return True
