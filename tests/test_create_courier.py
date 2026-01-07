import allure
import pytest

from data import (
    SUCCESSFUL_CREATION_REQUEST_BODY,
    CREATION_REQUEST_WITHOUT_ANY_PARAMS_BODY,
    CREATION_REQUEST_WITH_EXISTING_LOGIN_BODY
)
from helpers import (
    create_new_courier_data,
    get_list_for_create_courier_without_any_param,
    register_new_courier
)


class TestCreateCourier:
    @allure.title('Успешное создание курьера')
    def test_create_courier_success(self, delete_courier_after_test):
        courier_data = create_new_courier_data()
        new_courier_data = register_new_courier(courier_data)
        delete_courier_after_test.append(new_courier_data)

        assert new_courier_data['status_code'] == 201 and new_courier_data['login_pass'].get('login') != None, 'Не получилось создать нового курьера'

    @allure.title('Неудачная попытка создания идентичного курьера')
    def test_create_two_identical_courier_not_allowed(self, delete_courier_after_test):
        courier_data = create_new_courier_data()
        first_courier_login = register_new_courier(courier_data)
        second_courier_login = register_new_courier(courier_data)
        delete_courier_after_test.extend([first_courier_login, second_courier_login])

        assert second_courier_login['status_code'] == 409 and second_courier_login['login_pass'].get('login') == None, 'Получилось создать двух курьеров с инедтичными данными'

    @allure.title('Запрос создания курьера возвращает статус-код (201)')
    def test_success_request_return_correct_status_code(self, delete_courier_after_test):
        courier_data = create_new_courier_data()
        new_courier_data = register_new_courier(courier_data)
        delete_courier_after_test.append(new_courier_data)

        assert new_courier_data['status_code'] == 201, f'Ожидали получить статус-код 201, а получили {new_courier_data['status_code']}'
    
    @allure.title('Запрос создания курьера с существующим логином возвращает статус-код (409)')
    def test_request_with_existing_login_return_correct_status_code(self, delete_courier_after_test):
        courier_data = create_new_courier_data()
        first_courier_login = register_new_courier(courier_data)
        second_courier_login = register_new_courier(courier_data)
        delete_courier_after_test.extend([first_courier_login, second_courier_login])

        assert second_courier_login['status_code'] == 409, f'Ожидали получить статус-код 409, а получили {second_courier_login['status_code']}'

    @allure.title('Успешный запрос возвращает {SUCCESSFUL_CREATION_REQUEST_BODY}')
    def test_successful_request_return_correct_body(self, delete_courier_after_test):
        courier_data = create_new_courier_data()
        new_courier_data = register_new_courier(courier_data)
        response_text = new_courier_data.get('response').text
        delete_courier_after_test.append(new_courier_data)

        assert new_courier_data['status_code'] == 201 and response_text == SUCCESSFUL_CREATION_REQUEST_BODY, f'Ответ не соответствует ожидаемому: получили - {response_text}, а ожидали - {SUCCESSFUL_CREATION_REQUEST_BODY}'

    @allure.title('Запрос возвращает ошибку при отсутствии одного из полей')
    @pytest.mark.parametrize(
        'login, password, first_name, status_code', get_list_for_create_courier_without_any_param()
    )
    def test_request_with_one_empty_param_return_error(self, login, password, first_name, status_code, delete_courier_after_test):
        courier_data = {
            'login': login,
            'password': password,
            'first_name': first_name
        }
        new_courier_data = register_new_courier(courier_data)
        response_text = new_courier_data.get('response').json()
        delete_courier_after_test.append(new_courier_data)

        assert new_courier_data['status_code'] == 400 and response_text.get('message') == CREATION_REQUEST_WITHOUT_ANY_PARAMS_BODY, f'Ответ не соответствует ожидаемому: получили - {response_text.get('message')}, а ожидали - {CREATION_REQUEST_WITHOUT_ANY_PARAMS_BODY}'

    @allure.title('Возвращает ошибку при использования существующего логина')
    def test_creating_existing_courier_return_error(self, delete_courier_after_test):
        courier_data = create_new_courier_data()
        first_courier_login = register_new_courier(courier_data)
        second_courier_login = register_new_courier(courier_data)
        response_text = second_courier_login.get('response').json()
        
        delete_courier_after_test.extend([first_courier_login, second_courier_login])

        assert second_courier_login['status_code'] == 409 and response_text.get('message') == CREATION_REQUEST_WITH_EXISTING_LOGIN_BODY, f'Ответ не соответствует ожидаемому: получили - {response_text.get('message')}, а ожидали - {CREATION_REQUEST_WITH_EXISTING_LOGIN_BODY}'
