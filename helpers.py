import requests
import random
import string

from endpoints import Endpoints


def register_new_courier_and_return_login_password(payload):
    url = f'{Endpoints.URL}/{Endpoints.CREATE_COURIER}'
    login_pass = {}
    response = requests.post(url, data=payload)

    if response.status_code == 201:
        login_pass['login'] = payload['login']
        login_pass['password'] = payload['password']
        login_pass['first_name'] = payload['first_name']

    return {
        'login_pass': login_pass,
        'status_code': response.status_code,
        'response': response
    }

def generate_random_string():
    length = 10
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string

def create_new_courier_data():
    data = {
        'login': generate_random_string(),
        'password': generate_random_string(),
        'first_name': generate_random_string()
    }
    return data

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
    list = get_list_for_create_courier_without_any_param()
    list.extend([
        (courier_data['login'], courier_data['password'], courier_data['first_name'], 201),
        (courier_data['login'], courier_data['password'], courier_data['first_name'], 409)
    ])
    return list

def get_order_data(color=[]):
    string = generate_random_string()
    return (string, string, string, 1, '88888888888', 1, '2020-06-06', string, color)