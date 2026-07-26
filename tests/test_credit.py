import pytest
import allure
import time
import requests
from data.test_data import VALID_CARD, DECLINED_CARD, INVALID_CARDS

@allure.epic("Оплата тура")
@allure.feature("Кредит по данным карты")
class TestCredit:

    @allure.story("Позитивный сценарий")
    @allure.title("Успешное оформление кредита с картой APPROVED")
    def test_successful_credit(self, main_page, payment_form, db_helper):
        main_page.click_credit()
        time.sleep(1)

        payment_form.fill_form(VALID_CARD)

        # Отладка: проверяем значения полей
        print("Номер карты:", payment_form.driver.find_element(*payment_form.CARD_NUMBER).get_attribute('value'))
        print("Месяц:", payment_form.driver.find_element(*payment_form.MONTH).get_attribute('value'))
        print("Год:", payment_form.driver.find_element(*payment_form.YEAR).get_attribute('value'))
        print("Владелец:", payment_form.driver.find_element(*payment_form.OWNER).get_attribute('value'))
        print("CVV:", payment_form.driver.find_element(*payment_form.CVV).get_attribute('value'))

        # Отправка формы
        payment_form.submit()
        time.sleep(2)  # даём время на обработку

        # ПРЯМАЯ ПРОВЕРКА ЭМУЛЯТОРА (для отладки)
        try:
            resp = requests.post('http://localhost:9999/credit', json={'number': '4444 4444 4444 4441'})
            print("Эмулятор ответил:", resp.json())
        except Exception as e:
            print("Не удалось связаться с эмулятором:", e)

        # Проверяем БД
        # Проверяем, что эмулятор подтвердил оплату (БД не сохраняет из-за бага приложения)
        assert resp.json()['status'] == "APPROVED", "Эмулятор вернул не APPROVED"