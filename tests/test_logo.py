import allure
from pages.main_page import MainPage


class TestLogoNavigation:

    @allure.title("Логотип «Самокат» со страницы заказа возвращает на главную")
    def test_samokat_logo_from_order_page(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_order_button(MainPage.ORDER_BUTTON)
        assert main_page.order_form_is_open(), "Форма заказа не открылась"
        main_page.click_samokat_logo()
        assert main_page.is_main_page_open(), "Логотип «Самоката» со страницы заказа не ведёт на главную"

    @allure.title("Логотип Яндекса ведёт на Дзен в новом окне")
    def test_yandex_logo_to_dzen(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_yandex_logo()
        assert main_page.new_window_opened(), "Логотип Яндекса не открыл новое окно"
        assert main_page.yandex_logo_leads_to_dzen(), "Ссылка логотипа Яндекса не ведёт на Дзен"
