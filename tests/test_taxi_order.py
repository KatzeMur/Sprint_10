import pytest
import allure
from pages.main_page import MainPage
from pages.taxi_order_page import TaxiOrderPage
from pages.order_status_page import OrderStatusPage
from locators.locators import MainPageLocators
from data.data import BASE_URL, ADDRESS_FROM, ADDRESS_TO


class TestTaxiOrder:
    @allure.title("Проверка активности тарифа Рабочий")
    def test_working_tariff_is_active(self, setup_taxi_order):
        page, taxi_page = setup_taxi_order
        assert taxi_page.is_element_visible(TaxiOrderPage.TARIFF_CARD_WORKING)

    @allure.title("Проверка отображения описания тарифа во всплывающем окне")
    def test_tooltip_description_displayed(self, setup_taxi_order):
        page, taxi_page = setup_taxi_order
        taxi_page.hover_over_element(TaxiOrderPage.TOOLTIP_ICON)
        assert taxi_page.is_element_visible(TaxiOrderPage.TOOLTIP_DESCRIPTION)

    @allure.title("Проверка отображения поля Телефон")
    def test_phone_field_displayed(self, setup_taxi_order):
        page, taxi_page = setup_taxi_order
        assert taxi_page.is_element_visible(TaxiOrderPage.INPUT_PHONE)

    @allure.title("Проверка отображения способа оплаты")
    def test_payment_method_displayed(self, setup_taxi_order):
        page, taxi_page = setup_taxi_order
        assert taxi_page.is_element_visible(TaxiOrderPage.PAYMENT_METHOD)

    @allure.title("Проверка отображения поля Комментарий водителю")
    def test_comment_field_displayed(self, setup_taxi_order):
        page, taxi_page = setup_taxi_order
        assert taxi_page.is_element_visible(TaxiOrderPage.INPUT_COMMENT)

    @allure.title("Проверка отображения раздела Требования к заказу")
    def test_requirements_section_displayed(self, setup_taxi_order):
        page, taxi_page = setup_taxi_order
        taxi_page.click_element_js(TaxiOrderPage.REQUIREMENTS_HEADER)
        assert taxi_page.is_element_visible(TaxiOrderPage.REQUIREMENTS_SECTION)
        