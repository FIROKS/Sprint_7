import pytest

from endpoints import Endpoints
from helpers import register_new_courier, get_courier_id_by_login, delete_courier, send_post_request, send_put_request
from data import COURIER_LOGIN_DATA



@pytest.fixture
def register_new_courier_then_delete():
    couriers_data = []
    id = None

    def create_courier(payload):
        courier = register_new_courier(payload)
        couriers_data.append(courier)
        return courier
    
    yield create_courier

    for courier in couriers_data:
        try:
            id = get_courier_id_by_login(**courier['login_pass'])
            delete_courier(id)
            print(f'Удален пользователь с ID: {id}')
        except Exception as e:
            print(f'Ошибка удаления пользователя с ID: {id}: {e}')

@pytest.fixture(scope='session', autouse=True)
def register_constant_courier_then_delete():
    yield
    id = None
    try:
        id = get_courier_id_by_login(**COURIER_LOGIN_DATA['login_pass'])
        delete_courier(id)
        print(f'Удален пользователь с ID: {id}')
    except Exception as e:
        print(f'Ошибка удаления пользователя с ID: {id}: {e}')

@pytest.fixture
def register_new_order_then_delete():
    tracks = []

    def create_order(data):
        order = send_post_request(Endpoints.ORDER, data, 'Отправляем запрос на создание заказа')
        tracks.append(order.json()['track'])
        return order
    
    yield create_order

    for track in tracks:
        try:
            send_put_request(Endpoints.ORDER, {'track': track}, 'Отправляем запрос на удаление заказа')
            print(f'Удален заказа с трек-номером: {track}')
        except Exception as e:
            print(f'Ошибка удаления заказа с трек-номером: {track}: {e}')
