import pytest
import allure
from pages.main_page import MainPage
from data import FaqData

class TestFaq:
    @allure.title("Проверка текста ответа на вопрос №{question_index} в разделе «Вопросы о важном»")
    @pytest.mark.parametrize("question_index, expected_answer", FaqData.EXPECTED_ANSWERS.items())
    def test_faq_question_opens_correct_answer(self, driver, question_index, expected_answer):
        main_page = MainPage(driver)
        main_page.accept_cookies()
        main_page.scroll_to_faq()
        actual_answer = main_page.get_faq_answer_text(question_index)

        assert actual_answer == expected_answer, (
            f"Для вопроса №{question_index} ожидается текст '{expected_answer}', "
            f"но получен '{actual_answer}'"
        )