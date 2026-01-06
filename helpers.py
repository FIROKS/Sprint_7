import allure
import requests
import random
import string

from endpoints import Endpoints


@allure.step('{title}')
def send_post_request(url, data, title):
    return requests.post(url, data)

@allure.step('{title}')
def send_get_request(url, title):
    return requests.get(url)

@allure.step('{title}')
def send_put_request(url, data, title):
    return requests.put(url, data)

@allure.step('Регистрируем нового пользователя')
def register_new_courier(payload):
    login_pass = {}
    response = send_post_request(Endpoints.COURIER, payload, 'Отправляем запрос на создание нового пользователя')

    if response.status_code == 201:
        login_pass['login'] = payload['login']
        login_pass['password'] = payload['password']
        login_pass['first_name'] = payload['first_name']

    return {
        'login_pass': login_pass,
        'status_code': response.status_code,
        'response': response
    }

@allure.step('Авторизируемся для получения id курьера')
def get_courier_id_by_login(login, password, **kwargs):
    data = {
        'login': login,
        'password': password
    }
    response = send_post_request(Endpoints.LOGIN_COURIER, data, 'Отправляем запрос на авторизацию')
    return response.json()['id']

@allure.step('Удаляем курьера с {id}')
def delete_courier(id):
    requests.delete(f'{Endpoints.COURIER}/{id}')


@allure.step('Создаем данные для нового пользователя')
def create_new_courier_data():
    data = {
        'login': generate_random_string(),
        'password': generate_random_string(),
        'first_name': generate_random_string()
    }
    return data

@allure.step('Создаем константные данные курьера для сессии')
def get_constant_courier_data():
    return register_new_courier(create_new_courier_data()) 

def generate_random_string():
    length = 10
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string

def get_list_for_create_courier_without_any_param():
    list = []
    # Заполняет массив комбинациями без какого-то одого параметра
    for i in range(3):
        data = create_new_courier_data()
        match i:
             case 0:
                  list.append(('', data['password'], data['first_name'], 400))
             case 1:
                  list.append((data['login'], '', data['first_name'], 400))
             case 2:
                  list.append((data['login'], data['password'], '', 400))
    return list

def get_list_for_create_courier_parameterize():
    courier_data = create_new_courier_data()
    # Создает список комбинаций без какого-то одного параметра
    list = get_list_for_create_courier_without_any_param()
    # Добавляет в список дополнительные случаи с дополнительными статус-кодами для полной проверки
    list.extend([
        (courier_data['login'], courier_data['password'], courier_data['first_name'], 201),
        (courier_data['login'], courier_data['password'], courier_data['first_name'], 409)
    ])
    return list

@allure.step('Создаем данные для одного заказа')
def get_order_data(color=[]):
    string = generate_random_string()
    return (string, string, string, 1, '88888888888', 1, '2020-06-06', string, color)
