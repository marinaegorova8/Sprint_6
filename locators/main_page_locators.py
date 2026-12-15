from selenium.webdriver.common.by import By


class MainPageLocators:
    COOKIE_BUTTON = (By.ID, "rcc-confirm-button")

    LOGO_SCOOTER = (By.XPATH, "//a[contains(@class, 'Header_LogoScooter')]")
    LOGO_YANDEX = (By.XPATH, "//a[contains(@class, 'Header_LogoYandex')]")

    ORDER_BUTTON_HEADER = (By.XPATH, "//div[contains(@class, 'Header_Nav')]/button[text()='Заказать']")
    ORDER_BUTTON_BOTTOM = (By.XPATH, "//div[contains(@class, 'Home_FinishButton')]/button[text()='Заказать']")

    FAQ_SECTION = (By.XPATH, "//div[contains(@class, 'Home_FAQ')]")

    @staticmethod
    def faq_question_locator(index):
        return (By.ID, f"accordion__heading-{index}")

    @staticmethod
    def faq_answer_locator(index):
        return (By.ID, f"accordion__panel-{index}")