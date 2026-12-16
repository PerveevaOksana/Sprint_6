import allure
import pytest
from pages.main_page import MainPage
import data


@allure.epic("Главная страница")
@allure.feature("Вопросы о важном")
class TestFAQ:

    @allure.title("Проверяем ответ на вопрос №{question_index} в разделе «Вопросы о важном»")
    @pytest.mark.parametrize("question_index", range(len(data.FAQ_ANSWERS)))
    def test_faq_answer(self, driver, question_index):
        main_page = MainPage(driver)
        main_page.open()
        main_page.scroll_to_faq_section()
        main_page.click_question(question_index)

        assert main_page.is_answer_visible(question_index)
        assert main_page.get_answer_text(question_index) == data.FAQ_ANSWERS[question_index]
