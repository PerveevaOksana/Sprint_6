import pytest
from pages.main_page import MainPage
from data import FAQ_ANSWERS


# параметризация: один тест-метод = 8 независимых тестов, по одному на вопрос
@pytest.mark.parametrize("index", range(8))
def test_faq_answer_opens(driver, index):
    main_page = MainPage(driver)
    main_page.open()
    main_page.scroll_to_faq_section()

    main_page.click_question(index)

    assert main_page.is_answer_visible(index), (
        f"Ответ на вопрос №{index} не открылся"
    )
    actual_text = main_page.get_answer_text(index)
    assert actual_text == FAQ_ANSWERS[index], (
        f"Текст ответа на вопрос №{index} не совпадает с ожидаемым: "
        f"ожидали {FAQ_ANSWERS[index]!r}, получили {actual_text!r}"
    )
