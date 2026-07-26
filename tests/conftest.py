import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from pages.main_page import MainPage
from pages.payment_form import PaymentForm
from utils.db_helpers import DBHelper
import os

@pytest.fixture(scope='session')
def base_url():
    return os.getenv('BASE_URL', 'http://localhost:8080')

@pytest.fixture(scope='function')
def driver():
    options = Options()
    # options.add_argument('--headless')  # закомментировано — видим браузер
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()

@pytest.fixture(scope='function')
def main_page(driver, base_url):
    driver.get(base_url)
    return MainPage(driver)

@pytest.fixture(scope='function')
def payment_form(driver):
    return PaymentForm(driver)

@pytest.fixture(scope='function')
def db_helper():
    db_type = os.getenv('DB_TYPE', 'mysql')
    helper = DBHelper(db_type)
    yield helper
    helper.close()