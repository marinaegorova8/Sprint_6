import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    @allure.step("Принять куки, если баннер отображается")
    def accept_cookies(self):
        try:
            self.click_element(MainPageLocators.COOKIE_BUTTON)
        except Exception:
            pass

    @allure.step("Нажать на логотип «Самокат»")
    def click_scooter_logo(self):
        self.click_element(MainPageLocators.LOGO_SCOOTER)

    @allure.step("Нажать на логотип «Яндекс»")
    def click_yandex_logo(self):
        self.click_element(MainPageLocators.LOGO_YANDEX)

    @allure.step("Нажать на кнопку «Заказать» ({position})")
    def click_order_button(self, position):
        if position == "header":
            self.click_element(MainPageLocators.ORDER_BUTTON_HEADER)
        elif position == "bottom":
            self.scroll_to_element(MainPageLocators.ORDER_BUTTON_BOTTOM)
            self.click_element(MainPageLocators.ORDER_BUTTON_BOTTOM)

    @allure.step("Проскроллить до раздела «Вопросы о важном»")
    def scroll_to_faq(self):
        self.scroll_to_element(MainPageLocators.FAQ_SECTION)

    @allure.step("Нажать на вопрос №{index} и получить текст ответа")
    def get_faq_answer_text(self, index):
        question_locator = MainPageLocators.faq_question_locator(index)
        answer_locator = MainPageLocators.faq_answer_locator(index)
        self.scroll_to_element(question_locator)
        self.click_element(question_locator)
        return self.get_element_text(answer_locator)