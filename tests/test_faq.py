import pytest
from pages.main_page import MainPage


# один метод = 8 независимых тестов: по одному на каждый вопрос
@pytest.mark.parametrize("index", range(8))
def test_faq_answer_opens(driver, index):
    main_page = MainPage(driver)
    main_page.open()
    main_page.scroll_to_faq_section()

    main_page.click_question(index)

    assert main_page.is_answer_visible(index), (
        f"Ответ на вопрос №{index} не открылся"
    )
