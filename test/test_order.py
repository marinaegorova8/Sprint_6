import pytest
import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import OrderData, Urls

class TestOrder:
    @allure.title("Оформление заказа самоката через кнопку '{order_data[button_position]}'")
    @pytest.mark.parametrize("order_data", [OrderData.ORDER_1, OrderData.ORDER_2])
    def test_order_scooter_positive_flow(self, driver, order_data):
        main_page = MainPage(driver)
        main_page.accept_cookies()
        main_page.click_order_button(order_data["button_position"])

        order_page = OrderPage(driver)
        order_page.fill_customer_form(
            name=order_data["name"],
            surname=order_data["surname"],
            address=order_data["address"],
            metro=order_data["metro"],
            phone=order_data["phone"],
        )
        order_page.fill_rental_form(
            date=order_data["date"],
            rental_period=order_data["rental_period"],
            color=order_data["color"],
            comment=order_data["comment"],
        )
        order_page.confirm_order()

        assert order_page.is_order_success_displayed(), (
            "Окно с подтверждением успешного оформления заказа не отобразилось"
        )

    @allure.title("Переход на главную страницу «Самоката» при клике на логотип «Самокат»")
    def test_scooter_logo_redirects_to_main_page(self, driver):
        main_page = MainPage(driver)
        main_page.accept_cookies()
        main_page.click_order_button("header")
        main_page.click_scooter_logo()

        assert main_page.get_current_url() == Urls.MAIN_PAGE, (
            f"Ожидается переход на '{Urls.MAIN_PAGE}', но текущий URL: '{main_page.get_current_url()}'"
        )

    @allure.title("Открытие страницы Яндекса в новой вкладке при клике на логотип «Яндекс»")
    def test_yandex_logo_opens_yandex_in_new_tab(self, driver):
        main_page = MainPage(driver)
        main_page.accept_cookies()
        main_page.click_yandex_logo()
        main_page.switch_to_new_window()
        main_page.wait_for_url_contains(Urls.YANDEX_REDIRECT_URL)

        assert Urls.YANDEX_REDIRECT_URL in main_page.get_current_url(), (
            f"Ожидается переход на '{Urls.YANDEX_REDIRECT_URL}', но открылся URL: '{main_page.get_current_url()}'"
        )