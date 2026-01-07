import pytest

from endpoints import Endpoints
from helpers import get_courier_id_by_login, delete_courier, send_post_request, send_put_request
from data import COURIER_LOGIN_DATA


@pytest.fixture
def delete_courier_after_test():
    couriers_data = []
    id = None
    
    yield couriers_data

    for courier in couriers_data:
        try:
            id = get_courier_id_by_login(**courier['login_pass'])
            delete_courier(id)
            print(f'Удален пользователь с ID: {id}')
        except Exception as e:
            print(f'Ошибка удаления пользователя с ID: {id}: {e}')

@pytest.fixture(scope='session', autouse=True)
def delete_courier_after_all_tests():
    yield
    id = None
    try:
        id = get_courier_id_by_login(**COURIER_LOGIN_DATA['login_pass'])
        delete_courier(id)
        print(f'Удален пользователь с ID: {id}')
    except Exception as e:
        print(f'Ошибка удаления пользователя с ID: {id}: {e}')

@pytest.fixture
def delete_order_after_test():
    tracks = []
    
    yield tracks

    for track in tracks:
        try:
            send_put_request(Endpoints.ORDER, {'track': track}, 'Отправляем запрос на удаление заказа')
            print(f'Удален заказа с трек-номером: {track}')
        except Exception as e:
            print(f'Ошибка удаления заказа с трек-номером: {track}: {e}')
