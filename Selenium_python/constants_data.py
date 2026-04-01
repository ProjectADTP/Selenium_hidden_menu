from selenium.webdriver.common.by import By

CONFIG = {
    'base_url': 'https://www.saucedemo.com/',
    'expected_inventory_url': ['https://www.saucedemo.com/inventory.html', 'Products'],
    'expected_cart_url': ['https://www.saucedemo.com/cart.html', 'Your Cart'],
    'window_size': (1920, 1080),
    'screenshot_folder_name': 'Screenshots',
}


LOCATORS = {
    'login_page': {
        'username': [(By.ID, 'user-name'), 'Username'],
        'password': [(By.ID, 'password'), 'Password'],
        'login_button':[ (By.ID, 'login-button'), 'Login'],
        'error_text': [(By.XPATH, "//h3[@data-test='error']"), 'Error'],
        'error_close_button': [(By.XPATH, "//button[@class='error-button']"), 'Error Close Button'],
    },
    'products_page': {
        'title': (By.CLASS_NAME, 'title'),
        'item': (By.XPATH, "//div[@data-test='inventory-item']"),
        'add_to_cart_button': (By.XPATH, "//button[contains(@data-test, 'add-to-cart')]"),
        'cart_link': (By.XPATH, "//a[@class='shopping_cart_link']"),
        'menu': (By.XPATH, "//button[@id='react-burger-menu-btn']"),
        'logout_button': (By.XPATH, "//a[@id='logout_sidebar_link']"),
    },
    'cart_page': {
        'title': (By.CLASS_NAME, 'title'),
        'cart_item': (By.XPATH, "//div[@data-test='inventory-item']"),
    }
}


TEST_CASES = [
    {
        'name': 'Wrong_data',
        'login': 'wrong_user',
        'password': 'wrong_password',
        'expected_success': False,
        'expected_error': 'Epic sadface: Username and password do not match any user in this service'
    },
    {
        'name': 'Correct_data',
        'login': 'standard_user',
        'password': 'secret_sauce',
        'expected_success': True,
    }
]