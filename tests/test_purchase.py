import pytest
import allure
from data.test_data import VALID_CARD, DECLINED_CARD, INVALID_CARDS

@allure.epic("Оплата тура")
@allure.feature("Покупка по дебетовой карте")
class TestPurchase:

    @allure.story("Позитивный сценарий")
    @allure.title("Успешная оплата с валидной картой APPROVED")
    def test_successful_payment(self, main_page, payment_form, db_helper):
        main_page.click_buy()
        payment_form.fill_form(VALID_CARD)
        payment_form.submit()
        success_text = payment_form.get_success_text()
        assert "Успешно" in success_text or "Approved" in success_text, f"Не найден успешный статус, получено: {success_text}"
        # Проверка БД
        status = db_helper.get_last_payment_status('payment')
        assert status == "APPROVED", f"В БД статус {status}, ожидался APPROVED"

    @allure.story("Негативный сценарий")
    @allure.title("Отказ при оплате картой DECLINED")
    def test_declined_payment(self, main_page, payment_form, db_helper):
        main_page.click_buy()
        payment_form.fill_form(DECLINED_CARD)
        payment_form.submit()
        error_text = payment_form.get_error_text()
        assert "Ошибка" in error_text or "отказ" in error_text.lower(), f"Не получено сообщение об ошибке, получено: {error_text}"
        status = db_helper.get_last_payment_status('payment')
        assert status == "DECLINED", f"В БД статус {status}, ожидался DECLINED"

    @allure.story("Валидация полей")
    @allure.title("Проверка невалидных данных карты")
    @pytest.mark.parametrize("invalid_card", INVALID_CARDS, ids=[
        "короткий номер",
        "буквы в номере",
        "неверный месяц",
        "просроченный год",
        "пустой владелец",
        "короткий CVV"
    ])
    def test_invalid_card_data(self, main_page, payment_form, invalid_card):
        main_page.click_buy()
        payment_form.fill_form(invalid_card)
        payment_form.submit()
        # Ожидаем, что форма покажет ошибку валидации (не отправляет запрос)
        # Можно проверить, что сообщение об ошибке появилось, либо что кнопка не активна, либо что поле подсвечено красным.
        # Универсально: проверяем наличие любого сообщения об ошибке на странице.
        error_text = payment_form.get_error_text()
        assert error_text, "Сообщение об ошибке не появилось"

    @allure.story("Граничные значения")
    @allure.title("Оплата с картой, у которой истек срок (год меньше текущего)")
    def test_expired_card_year(self, main_page, payment_form):
        expired_card = VALID_CARD.copy()
        expired_card['year'] = '20'  # например, 2020 год
        main_page.click_buy()
        payment_form.fill_form(expired_card)
        payment_form.submit()
        error_text = payment_form.get_error_text()
        assert error_text, "Ошибка не появилась для просроченной карты"