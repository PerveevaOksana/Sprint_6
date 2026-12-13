import allure
import pytest
from pages.main_page import MainPage
import data


class TestOrderFlow:

    @allure.title("Позитивный сценарий заказа самоката")
    @pytest.mark.parametrize(
        "entry_button, order_data",
        [
            (MainPage.ORDER_BUTTON, data.ORDER_DATA[0]),
            (MainPage.ORDER_BUTTON_BOTTOM, data.ORDER_DATA[1]),
        ],
        ids=["верхняя кнопка заказа", "нижняя кнопка заказа"],
    )
    def test_full_order_flow(self, driver, entry_button, order_data):
        main_page = MainPage(driver)
        try:
            main_page.open()
            main_page.click_order_button(entry_button)
            main_page.fill_personal_info(order_data)
            main_page.fill_rental_info(order_data)
            main_page.confirm_order()

            assert main_page.is_order_confirmed(), "Попап «Заказ оформлен» не появился"
        except Exception:
            # при падении сохраняем снимок страницы для разбора
            driver.save_screenshot("test_failure.png")
            raise
