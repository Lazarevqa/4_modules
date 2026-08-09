from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage

class PaymentForm(BasePage):
    CARD_NUMBER = (By.XPATH, "//span[text()='Номер карты']/following-sibling::span//input")
    MONTH = (By.XPATH, "//span[text()='Месяц']/following-sibling::span//input")
    YEAR = (By.XPATH, "//span[text()='Год']/following-sibling::span//input")
    OWNER = (By.XPATH, "//span[text()='Владелец']/following-sibling::span//input")
    CVV = (By.XPATH, "//span[text()='CVC/CVV']/following-sibling::span//input")

    SUCCESS_MESSAGE = (By.XPATH, "//*[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'одобр') or contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'успешн')]")

    ERROR_MESSAGE = (By.XPATH, "//*[contains(@class, 'notification') or contains(@class, 'alert') or contains(@class, 'error') or contains(@class, 'message') or contains(@class, 'input__sub')]")

    def fill_form(self, card_data):
        self.wait.until(EC.visibility_of_element_located(self.CARD_NUMBER))
        self.fill(self.CARD_NUMBER, card_data['number'])
        self.fill(self.MONTH, card_data['month'])
        self.fill(self.YEAR, card_data['year'])
        self.fill(self.OWNER, card_data['owner'])
        self.fill(self.CVV, card_data['cvv'])

    def submit(self):
        button = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Продолжить')]"))
        )
        button.click()

    def get_success_text(self):
        return self.wait.until(EC.visibility_of_element_located(self.SUCCESS_MESSAGE)).text

    def get_error_text(self):
        return self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE)).text