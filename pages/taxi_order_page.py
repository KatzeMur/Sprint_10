from pages.base_page import BasePage
from locators.locators import TaxiOrderLocators


class TaxiOrderPage(BasePage):
    TARIFF_CARD_WORKING = TaxiOrderLocators.TARIFF_CARD_WORKING
    TOOLTIP_ICON = TaxiOrderLocators.TOOLTIP_ICON
    TOOLTIP_DESCRIPTION = TaxiOrderLocators.TOOLTIP_DESCRIPTION
    INPUT_PHONE = TaxiOrderLocators.INPUT_PHONE
    PAYMENT_METHOD = TaxiOrderLocators.PAYMENT_METHOD
    INPUT_COMMENT = TaxiOrderLocators.INPUT_COMMENT
    REQUIREMENTS_HEADER = TaxiOrderLocators.REQUIREMENTS_HEADER
    REQUIREMENTS_SECTION = TaxiOrderLocators.REQUIREMENTS_SECTION
    SWITCH_LAPTOP_TABLE = TaxiOrderLocators.SWITCH_LAPTOP_TABLE
    BUTTON_ORDER_SUBMIT = TaxiOrderLocators.BUTTON_ORDER_SUBMIT

    def get_tariff_card_working(self):
        return self.find_element(self.TARIFF_CARD_WORKING)

    def get_tooltip_icon(self):
        return self.find_element(self.TOOLTIP_ICON)

    def get_tooltip_description(self):
        return self.find_element(self.TOOLTIP_DESCRIPTION)

    def get_input_phone(self):
        return self.find_element(self.INPUT_PHONE)

    def get_payment_method(self):
        return self.find_element(self.PAYMENT_METHOD)

    def get_input_comment(self):
        return self.find_element(self.INPUT_COMMENT)

    def get_requirements_header(self):
        return self.find_element(self.REQUIREMENTS_HEADER)

    def get_requirements_section(self):
        return self.find_element(self.REQUIREMENTS_SECTION)

    def get_switch_laptop_table(self):
        return self.find_element(self.SWITCH_LAPTOP_TABLE)

    def get_button_order_submit(self):
        return self.find_element(self.BUTTON_ORDER_SUBMIT)
    