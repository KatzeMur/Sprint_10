from selenium.webdriver.common.by import By

# Локаторы для главной страницы Яндекс.Маршруты
INPUT_FROM = (By.ID, "from")
INPUT_TO = (By.ID, "to")

# Локаторы для точек маршрута на карте
ROUTE_PIN_START = (By.CSS_SELECTOR, ".ymaps-2-1-79-route-pin__label-0")
ROUTE_PIN_END = (By.CSS_SELECTOR, ".ymaps-2-1-79-route-pin__label-1")

# Локаторы для блока выбора маршрута
ROUTE_BLOCK = (By.CSS_SELECTOR, ".type-picker.shown")
ROUTE_TEXT_NORMAL = (By.CSS_SELECTOR, ".results-text .text")
ROUTE_DURATION_NORMAL = (By.CSS_SELECTOR, ".results-text .duration")
ROUTE_TEXT_SAME_ADDRESS = (By.CSS_SELECTOR, ".results-text .text")
ROUTE_DURATION_SAME_ADDRESS = (By.CSS_SELECTOR, ".results-text .duration")

# Локаторы для табов маршрута
MODE_OPTIMAL = (By.XPATH, "//div[@class='mode' and text()='Оптимальный']")
MODE_FAST = (By.XPATH, "//div[@class='mode active' and text()='Быстрый']")
MODE_CUSTOM = (By.XPATH, "//div[@class='mode' and text()='Свой']")
MODE_OPTIMAL_ACTIVE = (By.XPATH, "//div[@class='mode active' and text()='Оптимальный']")

# Локаторы для типов передвижения
TYPE_CAR = (By.CSS_SELECTOR, ".types-container .type:nth-child(1)")
TYPE_WALK = (By.CSS_SELECTOR, ".types-container .type:nth-child(2)")
TYPE_TAXI = (By.CSS_SELECTOR, ".types-container .type:nth-child(3)")
TYPE_BIKE = (By.CSS_SELECTOR, ".types-container .type:nth-child(4)")
TYPE_SCOOTER = (By.CSS_SELECTOR, ".types-container .type:nth-child(5)")
TYPE_DRIVE = (By.CSS_SELECTOR, ".types-container .type.drive")

# Локаторы для кнопок заказа
BUTTON_CALL_TAXI = (By.XPATH, "//button[text()='Вызвать такси']")
BUTTON_BOOK_DRIVE = (By.XPATH, "//button[text()='Забронировать']")

# Локаторы для формы заказа такси
TARIFF_CARD_WORKING = (By.CSS_SELECTOR, ".tcard.active .tcard-title")
TOOLTIP_ICON = (By.CSS_SELECTOR, ".tcard.active .i-button")
TOOLTIP_DESCRIPTION = (By.CSS_SELECTOR, ".__react_component_tooltip .i-dPrefix")
INPUT_PHONE = (By.CSS_SELECTOR, ".np-button input, .np-button")
PAYMENT_METHOD = (By.CSS_SELECTOR, ".pp-button")
INPUT_COMMENT = (By.ID, "comment")
REQUIREMENTS_HEADER = (By.CSS_SELECTOR, ".reqs-header")
REQUIREMENTS_SECTION = (By.CSS_SELECTOR, ".reqs-body")
SWITCH_LAPTOP_TABLE = (By.CSS_SELECTOR, ".switch-input")

# Локаторы для флоу заказа (поиск и завершение)
BUTTON_ORDER_SUBMIT = (By.CSS_SELECTOR, ".smart-button")
ORDER_SEARCH_TITLE = (By.XPATH, "//div[contains(text(), 'Поиск машины')]")
ORDER_TIMER = (By.CSS_SELECTOR, ".order-header-time")
ORDER_COMPLETED_TITLE = (By.CSS_SELECTOR, ".order-header-title")
BUTTON_DETAILS = (By.CSS_SELECTOR, ".order-button img[alt='burger']")
ORDER_COST_TEXT = (By.XPATH, "//div[contains(text(), 'Стоимость') and contains(@class, 'o-d-sh')]")
BUTTON_CANCEL_MODAL = (By.CSS_SELECTOR, ".order-button img[alt='close']")
BUTTON_CANCEL_ORDER = (By.XPATH, "//div[@class='order-btn-group']//div[text()='Отменить']")