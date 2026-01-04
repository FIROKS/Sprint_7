import allure
import pytest
import requests

from helpers import generate_random_string
from endpoints import Endpoints
from data import (
    COURIER_LOGIN_DATA,
    LOGIN_WITH_WRONG_LOGIN_OR_PASSWORD,
    LOGIN_WITHOUT_LOGIN_OR_PASSWORD,
    LOGIN_WITH_UNEXISTING_LOGIN_AND_PASSWORD,
    LIST_FOR_ANY_EMPTY_PARAM_PARAMETRIZE
)


class TestLoginCourier():
    ENDPOINT = f'{Endpoints.URL}/{Endpoints.LOGIN_COURIER}'

    @allure.title('Курьер может авторизоваться')
    def test_successful_login(self):
        data = {
            'login': COURIER_LOGIN_DATA['login_pass'].get('login'),
            'password': COURIER_LOGIN_DATA['login_pass'].get('password')
        }
        response = requests.post(self.ENDPOINT, data)

        assert 'id' in response.json(), 'Не получилось авторизоваться используя корректные данные'

    @allure.title('Для авторизации нужно передать все обязательные параметры')
    def test_auth_with_all_required_params(self):
        data = {
            'login': COURIER_LOGIN_DATA['login_pass'].get('login'),
            'password': COURIER_LOGIN_DATA['login_pass'].get('password')
        }
        response = requests.post(self.ENDPOINT, data)

        assert 'id' in response.json(), 'Не получилось авторизоваться с использованием обязательных параметров'

    @allure.title('Запрос вернёт ошибку, при неправильном логине')
    def test_wrong_login_return_error(self):
        data = {
            'login': 'aaaaa',
            'password': COURIER_LOGIN_DATA['login_pass'].get('password')
        }
        response = requests.post(self.ENDPOINT, data)
        assert response.json()['message'] == LOGIN_WITH_WRONG_LOGIN_OR_PASSWORD, 'Фактический текст сообщения не равен ожидаемому'

    @allure.title('Запрос вернёт ошибку, при неправильном пароле')
    def test_wrong_password_return_error(self):
        data = {
            'login': COURIER_LOGIN_DATA['login_pass'].get('login'),
            'password': 'aaaaa'
        }
        response = requests.post(self.ENDPOINT, data)
        assert response.json()['message'] == LOGIN_WITH_WRONG_LOGIN_OR_PASSWORD, 'Фактический текст сообщения не равен ожидаемому'

    @allure.title('Запрос возвращает ошибку, при отсутствии какого-то параметра')
    @pytest.mark.parametrize(
        'login, password', LIST_FOR_ANY_EMPTY_PARAM_PARAMETRIZE
    )
    def test_request_with_any_empty_param(self, login, password):
        data = {
            'login': login,
            'password': password
        }
        response = requests.post(self.ENDPOINT, data)
        assert response.json()['message'] == LOGIN_WITHOUT_LOGIN_OR_PASSWORD, f'Получилось залогиниться с отсутствующим {"логином" if password else "паролем"}'

    @allure.title('При авторизации под несуществующим пользователем, запрос возвращает ошибку')
    def test_login_with_unexisting_corier_return_error(self):
        data = {
            'login': generate_random_string(),
            'password': generate_random_string()
        }
        response = requests.post(self.ENDPOINT, data)
        assert response.json()['message'] == LOGIN_WITH_UNEXISTING_LOGIN_AND_PASSWORD, f'Получилось залогиниться c несуществующей парой логин-пароль'

    @allure.title('Успешный запрос возвращает "id"')
    def test_successful_request_return_id(self):
        data = {
            'login': COURIER_LOGIN_DATA['login_pass']['login'],
            'password': COURIER_LOGIN_DATA['login_pass']['password']
        }
        response = requests.post(self.ENDPOINT, data)

        assert 'id' in response.json(), 'Успешный запрос не возвращает "id"'
