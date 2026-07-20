import pytest
import allure
from pages.main_page import MainPage
from pages.taxi_order_page import TaxiOrderPage
from pages.order_status_page import OrderStatusPage
from data.data import BASE_URL, ADDRESS_FROM, ADDRESS_TO


class TestTaxiOrder:
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        self.page = MainPage(driver)
        self.page.open(BASE_URL)
        self.page.get_input_from().send_keys(ADDRESS_FROM)
        self.page.get_input_to().send_keys(ADDRESS_TO)
        self.page.is_element_visible(MainPage.ROUTE_BLOCK)
        self.page.get_mode_fast().click()
        self.page.is_element_visible(MainPage.BUTTON_CALL_TAXI)
        self.taxi_page = self.page.click_call_taxi()

    @allure.title("Проверка активности тарифа Рабочий")
    def test_working_tariff_is_active(self):
        assert self.taxi_page.is_element_visible(TaxiOrderPage.TARIFF_CARD_WORKING)

    @allure.title("Проверка отображения описания тарифа во всплывающем окне")
    def test_tooltip_description_displayed(self):
        self.taxi_page.hover_over_element(TaxiOrderPage.TOOLTIP_ICON)
        assert self.taxi_page.is_element_visible(TaxiOrderPage.TOOLTIP_DESCRIPTION)

    @allure.title("Проверка отображения поля Телефон")
    def test_phone_field_displayed(self):
        assert self.taxi_page.is_element_visible(TaxiOrderPage.INPUT_PHONE)

    @allure.title("Проверка отображения способа оплаты")
    def test_payment_method_displayed(self):
        assert self.taxi_page.is_element_visible(TaxiOrderPage.PAYMENT_METHOD)

    @allure.title("Проверка отображения поля Комментарий водителю")
    def test_comment_field_displayed(self):
        assert self.taxi_page.is_element_visible(TaxiOrderPage.INPUT_COMMENT)

    @allure.title("Проверка отображения раздела Требования к заказу")
    def test_requirements_section_displayed(self):
        self.taxi_page.get_requirements_header().click()
        assert self.taxi_page.is_element_visible(TaxiOrderPage.REQUIREMENTS_SECTION)
        