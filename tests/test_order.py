import allure
import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
import data


@allure.epic("Оформление заказа")
class TestOrder:

    @allure.title("Оформляем заказ через точку входа «{entry_point}», набор данных №{data_index}")
    @pytest.mark.parametrize("entry_point", ["header", "bottom"])
    @pytest.mark.parametrize("data_index", range(len(data.ORDER_DATA)))
    def test_create_order(self, driver, entry_point, data_index):
        info = data.ORDER_DATA[data_index]

        main_page = MainPage(driver)
        main_page.open()
        main_page.click_order_button(entry_point)

        order_page = OrderPage(driver)
        assert order_page.order_form_is_open()
        order_page.fill_personal_info(info)

        assert order_page.rental_form_is_open()
        order_page.fill_rental_info(info)
        order_page.confirm_order()

        assert order_page.is_order_confirmed()
