import pytest
import allure
from data.test_data import VALID_CARD, DECLINED_CARD, INVALID_CARDS

@allure.epic('Оплата тура')
@allure.feature('Кредит по данным карты')
class TestCredit:

    @allure.story('Позитивный сценарий')
    @allure.title('Успешное оформление кредита с картой APPROVED')
    def test_successful_credit(self, main_page, payment_form, db_helper):
        main_page.click_credit()
        payment_form.fill_form(VALID_CARD)
        payment_form.submit()

        # UI - проверяем, что в тексте есть 'одобр' или 'успеш' (регистронезависимо)
        success_text = payment_form.get_success_text()
        assert 'одобр' in success_text.lower() or 'успеш' in success_text.lower(), \
            f'Сообщение об успехе не найдено, получено: {success_text}'

        # БД
        status = db_helper.get_last_payment_status('credit')
        assert status == 'APPROVED', f'Статус в БД: {status}, ожидался APPROVED'

    @allure.story('Негативный сценарий')
    @allure.title('Отказ при оформлении кредита с картой DECLINED')
    def test_declined_credit(self, main_page, payment_form, db_helper):
        main_page.click_credit()
        payment_form.fill_form(DECLINED_CARD)
        payment_form.submit()

        error_text = payment_form.get_error_text()
        assert 'Ошибка' in error_text or 'отказ' in error_text.lower(), \
            f'Сообщение об ошибке не найдено, получено: {error_text}'

        status = db_helper.get_last_payment_status('credit')
        assert status == 'DECLINED', f'Статус в БД: {status}, ожидался DECLINED'

    @allure.story('Валидация полей')
    @allure.title('Проверка невалидных данных при оформлении кредита')
    @pytest.mark.parametrize('invalid_card', INVALID_CARDS, ids=[
        'короткий номер',
        'буквы в номере',
        'неверный месяц',
        'просроченный год',
        'пустой владелец',
        'короткий CVV'
    ])
    def test_invalid_credit_data(self, main_page, payment_form, db_helper, invalid_card):
        initial_count = db_helper.get_credit_count()

        main_page.click_credit()
        payment_form.fill_form(invalid_card)
        payment_form.submit()

        error_text = payment_form.get_error_text()
        assert error_text, 'Сообщение об ошибке не появилось'

        new_count = db_helper.get_credit_count()
        assert new_count == initial_count, \
            f'Количество записей изменилось: было {initial_count}, стало {new_count}'