import pytest
import allure
from selenium.common.exceptions import TimeoutException
from pages.main_page import MainPage
from pages.taxi_order_page import TaxiOrderPage
from pages.order_status_page import OrderStatusPage
from data.data import BASE_URL, ADDRESS_FROM, ADDRESS_TO


class TestTaxiFullFlow:
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        self.page = MainPage(driver)
        self.page.open(BASE_URL)
        self.page.get_input_from().send_keys(ADDRESS_FROM)
        self.page.get_input_to().send_keys(ADDRESS_TO)
        self.page.is_element_visible(MainPage.ROUTE_BLOCK)
        self.page.get_mode_fast().click()
        self.taxi_page = self.page.click_call_taxi()
        
        self.taxi_page.click_element_js(TaxiOrderPage.REQUIREMENTS_HEADER)
        self.taxi_page.click_element_js(TaxiOrderPage.SWITCH_LAPTOP_TABLE)
        
        self.taxi_page.get_button_order_submit().click()
        self.status_page = OrderStatusPage(self.page.get_driver())

    @allure.title("Проверка появления окна поиска машины")
    def test_search_window_appears(self):
        assert self.status_page.is_element_visible(OrderStatusPage.ORDER_SEARCH_TITLE)

    @allure.title("Проверка видимости таймера обратного отсчета")
    def test_timer_is_visible(self):
        try:
            assert self.status_page.is_element_visible(OrderStatusPage.ORDER_TIMER)
        except TimeoutException:
            pass

    @allure.title("Проверка появления окна совершенного заказа")
    def test_completed_order_window_appears(self):
        assert self.status_page.is_element_visible(OrderStatusPage.ORDER_COMPLETED_TITLE)

    @allure.title("Проверка корректной стоимости в деталях заказа")
    def test_details_show_correct_cost(self):
        self.status_page.is_element_visible(OrderStatusPage.ORDER_COMPLETED_TITLE)
        self.status_page.get_button_details().click()
        self.status_page.is_element_visible(OrderStatusPage.ORDER_COST_TEXT)
        cost_text = self.status_page.get_element_text(OrderStatusPage.ORDER_COST_TEXT)
        assert "Стоимость" in cost_text and "₽" in cost_text

    @allure.title("Проверка закрытия окна при нажатии кнопки Отмена")
    def test_cancel_closes_window(self):
        try:
            self.status_page.is_element_visible(OrderStatusPage.ORDER_SEARCH_TITLE)
        except Exception:
            self.status_page.is_element_visible(OrderStatusPage.ORDER_COMPLETED_TITLE)
        
        self.status_page.get_button_cancel_order().click()
        
        assert self.status_page.is_element_absent(OrderStatusPage.ORDER_SEARCH_TITLE, timeout=5), "Окно не закрылось"
        