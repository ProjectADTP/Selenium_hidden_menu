#Импорт модуля time для работы с задержками
import time
# Импорт необходимых модулей Selenium для работы с Chrome
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.keys import Keys
# Импорт webdriver-manager для автоматической установки драйвера Chrome последней версии
from webdriver_manager.chrome import ChromeDriverManager
#Импорт констант с данными конфигурационных файлов, локаторов, параметров тестов
from constants_data import CONFIG, LOCATORS, TEST_CASES


def get_options(): # Опции драйвера с отключенными разрешениями и уведомлениями
    options = webdriver.ChromeOptions()
    # Не открывать браузер (режим headless)
    options.add_argument("--headless")
    options.add_experimental_option("excludeSwitches", ['enable-automation'])
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-infobars")
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
        "profile.default_content_setting_values.notifications": 2,
        "profile.default_content_setting_values.geolocation": 2,
        "profile.default_content_setting_values.media_stream": 2,
        "translate": {"enabled": False},
    }
    options.add_experimental_option("prefs", prefs)
    return options


def try_to_authorization(test_case, driver):
    # Заполнение поля логина
    fill_in_the_fields(
        driver,
        LOCATORS.get('login_page')['username'],
        test_case.get('login')
    )
    # Заполнение поля пароля
    fill_in_the_fields(
        driver,
        LOCATORS.get('login_page')['password'],
        test_case.get('password')
    )

    # Нажатие на клавишу Enter для авторизации
    driver.find_element(*LOCATORS.get('login_page')['login_button'][0]).send_keys(Keys.ENTER)
    # Вывод сообщения в консоль
    print(f"Клавиша ENTER нажата\n")
    time.sleep(3) # Задержка перед выполнением следующей команды

    # Проверка совпадения текущего адреса страницы с адресом страницы списка товаров
    assert driver.current_url == CONFIG['expected_inventory_url'][0], \
        f"URL не совпадает!\nОжидался: {CONFIG['expected_inventory_url'][0]}, получен: {driver.current_url}"

    # Проверка что страница загружена
    actual_text = driver.find_element(*LOCATORS['products_page']['title']).text
    assert actual_text == CONFIG['expected_inventory_url'][1], \
        f"Ошибка! Ожидался текст: '{CONFIG['expected_inventory_url'][1]}', получен: '{actual_text}"


def fill_in_the_fields(driver, locator, field_value):
    # Установка значения в поле по локатору
    field = driver.find_element(*locator[0])
    # Выделяем всё поле
    field.send_keys(Keys.CONTROL + 'a')
    print(f"Выделяем поле {locator[1]}")
    #Удаляем содержимое поля
    field.send_keys(Keys.DELETE)
    print(f"Очищаем поле {locator[1]}")
    # Ввод значений в поле
    field.send_keys(field_value)
    # Вывод сообщения в консоль
    print(f"Поле \"{locator[1]}\" заполнено, данными: {field.get_attribute('value')}")
    time.sleep(1) # Задержка перед выполнением следующей команды


def main(): # Основная программа
    # Получение web драйвера браузера Chrome
    driver = webdriver.Chrome(
        options=get_options(),
        service=ChromeService(ChromeDriverManager().install())
    )

    # Переход на указанную страницу в браузере
    driver.get(CONFIG.get('base_url'))
    # Установка размера окна браузера в разрешение 1920x1080 (FHD)
    driver.set_window_size(*CONFIG.get('window_size'))
    print("Сайт открыт")

    #Авторизация на странице
    try_to_authorization(
        next((data for data in TEST_CASES if data['name'] == 'Correct_data'),
             None),
        driver
    )
    print(f"Авторизация пройдена!\n") # Вывод сообщения в консоль

    # Открытие скрытого меню
    driver.find_element(*LOCATORS.get('products_page')['menu']).click()
    print("Открытие скрытого меню")
    time.sleep(0.5)  # Задержка

    # Нажатие кнопки выхода из системы
    driver.find_element(*LOCATORS.get('products_page')['logout_button']).click()
    print("Кнопка выхода из системы нажата")

    # Проверка корректного перехода на главную страницу
    assert driver.current_url == CONFIG.get('base_url')
    print("Проверка корректного перехода на главную страницу пройдена")

    time.sleep(3) #Задержка
    driver.quit() # Закрытие браузера
    print("Сайт закрыт")  # Вывод сообщения в консоль


if __name__ == '__main__':
    main()