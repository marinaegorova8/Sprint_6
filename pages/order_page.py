import allure
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators

class OrderPage(BasePage):
    @allure.step("Заполнить первую часть формы заказа («Для кого самокат»)")
    def fill_customer_form(self, name, surname, address, metro, phone):
        self.enter_text(OrderPageLocators.NAME_INPUT, name)
        self.enter_text(OrderPageLocators.SURNAME_INPUT, surname)
        self.enter_text(OrderPageLocators.ADDRESS_INPUT, address)
        self.click_element(OrderPageLocators.METRO_INPUT)
        self.enter_text(OrderPageLocators.METRO_INPUT, metro)
        self.click_element(OrderPageLocators.metro_station_option(metro))
        self.enter_text(OrderPageLocators.PHONE_INPUT, phone)
        self.click_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step("Выбрать цвет самоката: {color}")
    def select_scooter_color(self, color):
        if color == "black":
            self.click_element(OrderPageLocators.COLOR_BLACK_CHECKBOX)
        elif color == "grey":
            self.click_element(OrderPageLocators.COLOR_GREY_CHECKBOX)

    @allure.step("Заполнить вторую часть формы заказа («Про аренду»)")
    def fill_rental_form(self, date, rental_period, color, comment):
        self.enter_text(OrderPageLocators.DATE_INPUT, date)
        self.find_visible_element(OrderPageLocators.DATE_INPUT).send_keys(Keys.ENTER)
        self.click_element(OrderPageLocators.RENTAL_PERIOD_DROPDOWN)
        self.click_element(OrderPageLocators.rental_period_option(rental_period))
        self.select_scooter_color(color)
        self.enter_text(OrderPageLocators.COMMENT_INPUT, comment)
        self.click_element(OrderPageLocators.ORDER_SUBMIT_BUTTON)

    @allure.step("Подтвердить оформление заказа во всплывающем окне")
    def confirm_order(self):
        self.click_element(OrderPageLocators.CONFIRM_YES_BUTTON)

    @allure.step("Проверить, что появилось окно об успешном создании заказа")
    def is_order_success_displayed(self):
        return self.find_visible_element(OrderPageLocators.ORDER_SUCCESS_HEADER).is_displayed()