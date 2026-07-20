import pytest
from selenium import webdriver


@pytest.fixture(scope="function")
def driver():
    options = webdriver.ChromeOptions()
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()
    