from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class BasePage:
    def __init__(self, driver):
        self._driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_driver(self):
        return self._driver

    def find_element(self, locator):
        return self._driver.find_element(*locator)

    def is_element_visible(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.is_displayed()

    def is_element_absent(self, locator, timeout=10):
        try:
            WebDriverWait(self._driver, timeout).until_not(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def get_element_text(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    def hover_over_element(self, locator):
        from selenium.webdriver.common.action_chains import ActionChains
        element = self.find_element(locator)
        ActionChains(self._driver).move_to_element(element).perform()

    def click_element_js(self, locator):
        element = self.find_element(locator)
        self._driver.execute_script("arguments[0].click();", element)

    def open(self, url):
        self._driver.get(url)
        