import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage


@allure.epic("Главная страница")
@allure.feature("Логотипы в шапке")
class TestLogo:

    @allure.title("Логотип «Самоката» возвращает на главную страницу")
    def test_samokat_logo_returns_to_main_page(self, driver):
        # начинаем не с главной: иначе заголовок «Вопросы о важном»
        # виден ещё до клика и тест не доказывает работу логотипа
        order_page = OrderPage(driver)
        order_page.open()

        main_page = MainPage(driver)
        main_page.accept_cookies()
        main_page.click_samokat_logo()

        assert main_page.is_main_page_open()

    @allure.title("Логотип Яндекса открывает Дзен в новом окне")
    def test_yandex_logo_opens_dzen_in_new_window(self, driver):
        main_page = MainPage(driver)
        main_page.open()

        original_window = main_page.get_current_window()
        main_page.click_yandex_logo()
        main_page.switch_to_new_window(original_window)
        main_page.wait_for_url_contains("dzen.ru")

        assert "dzen.ru" in main_page.get_current_url()
