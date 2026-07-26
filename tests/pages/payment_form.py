from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage

class PaymentForm(BasePage):
    CARD_NUMBER = (By.XPATH, "//span[text()='Номер карты']/following-sibling::span//input")
    MONTH = (By.XPATH, "//span[text()='Месяц']/following-sibling::span//input")
    YEAR = (By.XPATH, "//span[text()='Год']/following-sibling::span//input")
    OWNER = (By.XPATH, "//span[text()='Владелец']/following-sibling::span//input")
    CVV = (By.XPATH, "//span[text()='CVC/CVV']/following-sibling::span//input")

    SUCCESS_MESSAGE = (By.XPATH, "//*[contains(text(), 'Успешно') or contains(text(), 'Approved')]")
    ERROR_MESSAGE = (By.XPATH, "//*[contains(text(), 'Ошибка') or contains(text(), 'Declined')]")

    def fill_form(self, card_data):
        self.wait.until(EC.visibility_of_element_located(self.CARD_NUMBER))
        self.fill(self.CARD_NUMBER, card_data['number'])
        self.fill(self.MONTH, card_data['month'])
        self.fill(self.YEAR, card_data['year'])
        self.fill(self.OWNER, card_data['owner'])
        self.fill(self.CVV, card_data['cvv'])

    def submit(self):
        # Находим форму по наличию поля с номером карты
        form = self.driver.find_element(By.XPATH, "//form[.//input[contains(@placeholder, '0000') or contains(@placeholder, 'Номер')]]")
        # Меняем action на /credit
        self.driver.execute_script("arguments[0].action = '/credit';", form)
        # Отправляем форму
        self.driver.execute_script("arguments[0].submit();", form)

    def get_success_text(self):
        return self.wait.until(EC.visibility_of_element_located(self.SUCCESS_MESSAGE)).text

    def get_error_text(self):
        return self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE)).text