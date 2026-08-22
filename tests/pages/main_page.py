from selenium.webdriver.common.by import By
from .base_page import BasePage

class MainPage(BasePage):
    BUY_BUTTON = (By.XPATH, '//button[.//span[contains(text(), "Купить")]]')
    CREDIT_BUTTON = (By.XPATH, '//button[.//span[contains(text(), "Купить в кредит")]]')

    def click_buy(self):
        self.click(self.BUY_BUTTON)

    def click_credit(self):
        self.click(self.CREDIT_BUTTON)