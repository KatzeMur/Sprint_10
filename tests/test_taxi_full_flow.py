import pytest
import allure
from selenium.common.exceptions import TimeoutException
from pages.main_page import MainPage
from pages.taxi_order_page import TaxiOrderPage
from pages.order_status_page import OrderStatusPage
from locators.locators import MainPageLocators
from data.data import BASE_URL, ADDRESS_FROM, ADDRESS_TO


class TestTaxiFullFlow:
    @allure.title("Проверка появления окна поиска машины")
    def test_search_window_appears(self, setup_taxi_full_flow):
        page, taxi_page = setup_taxi_full_flow
        status_page = OrderStatusPage(page.get_driver())
        assert status_page.is_element_visible(OrderStatusPage.ORDER_SEARCH_TITLE)

    @allure.title("Проверка видимости таймера обратного отсчета")
    def test_timer_is_visible(self, setup_taxi_full_flow):
        page, taxi_page = setup_taxi_full_flow
        status_page = OrderStatusPage(page.get_driver())
        assert status_page.is_element_visible(OrderStatusPage.ORDER_TIMER)

    @allure.title("Проверка появления окна совершенного заказа")
    def test_completed_order_window_appears(self, setup_taxi_full_flow):
        page, taxi_page = setup_taxi_full_flow
        status_page = OrderStatusPage(page.get_driver())
        assert status_page.is_element_visible(OrderStatusPage.ORDER_COMPLETED_TITLE)

    @allure.title("Проверка корректной стоимости в деталях заказа")
    def test_details_show_correct_cost(self, setup_taxi_full_flow):
        page, taxi_page = setup_taxi_full_flow
        status_page = OrderStatusPage(page.get_driver())
        status_page.is_element_visible(OrderStatusPage.ORDER_COMPLETED_TITLE)
        status_page.get_button_details().click()
        status_page.is_element_visible(OrderStatusPage.ORDER_COST_TEXT)
        cost_text = status_page.get_element_text(OrderStatusPage.ORDER_COST_TEXT)
        assert "Стоимость" in cost_text and "₽" in cost_text

    @allure.title("Проверка закрытия окна при нажатии кнопки Отмена")
    def test_cancel_closes_window(self, setup_taxi_full_flow):
        page, taxi_page = setup_taxi_full_flow
        status_page = OrderStatusPage(page.get_driver())
        status_page.is_element_visible(OrderStatusPage.ORDER_SEARCH_TITLE)
        status_page.is_element_visible(OrderStatusPage.BUTTON_CANCEL_ORDER)
        status_page.click_element_js(OrderStatusPage.BUTTON_CANCEL_ORDER)

        assert status_page.is_element_absent(OrderStatusPage.ORDER_SEARCH_TITLE, timeout=10), "Окно не закрылось"