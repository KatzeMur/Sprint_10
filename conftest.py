import pytest
from selenium import webdriver
from pages.main_page import MainPage
from pages.taxi_order_page import TaxiOrderPage
from pages.order_status_page import OrderStatusPage
from locators.locators import MainPageLocators
from data.data import BASE_URL, ADDRESS_FROM, ADDRESS_TO


@pytest.fixture(scope="function")
def driver():
    options = webdriver.ChromeOptions()
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


@pytest.fixture(scope="function")
def setup_page(driver):
    page = MainPage(driver)
    page.open(BASE_URL)
    page.get_input_from().send_keys(ADDRESS_FROM)
    page.get_input_to().send_keys(ADDRESS_TO)
    page.is_element_visible(MainPageLocators.ROUTE_BLOCK)
    return page


@pytest.fixture(scope="function")
def setup_taxi_order(setup_page):
    page = setup_page
    page.get_mode_fast().click()
    page.is_element_visible(MainPageLocators.BUTTON_CALL_TAXI)
    taxi_page = page.click_call_taxi()
    return page, taxi_page


@pytest.fixture(scope="function")
def setup_taxi_full_flow(setup_page):
    page = setup_page
    page.get_mode_fast().click()
    taxi_page = page.click_call_taxi()

    taxi_page.click_element_js(TaxiOrderPage.REQUIREMENTS_HEADER)
    taxi_page.click_element_js(TaxiOrderPage.SWITCH_LAPTOP_TABLE)

    taxi_page.get_button_order_submit().click()

    return page, taxi_page