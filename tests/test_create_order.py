import allure
import pytest
import json

from helpers import get_order_data, send_post_request
from endpoints import Endpoints


class TestCreateOrder:
    @allure.title('Успешное оформление заказа с указанием одного из цветов')
    @pytest.mark.parametrize(
        'firstName, lastName, address, metroStation, phone, rentTime, deliveryDate, comment, color', [
            get_order_data(['BLACK']),
            get_order_data(['GREY'])
        ]
    )
    def test_successful_order_with_one_color(self, firstName, lastName, address, metroStation, phone, rentTime, deliveryDate, comment, color, delete_order_after_test):
        data = json.dumps({
            'firstName': firstName,
            'lastName': lastName,
            'address': address,
            'metroStation': metroStation,
            'phone': phone,
            'rentTime': rentTime,
            'deliveryDate': deliveryDate,
            'comment': comment,
            'color': color
        })
        response = send_post_request(Endpoints.ORDER, data, 'Отправляем запрос на создание заказа')
        delete_order_after_test.append(response.json()['track'])

        assert response.status_code == 201, 'Не удалось создать заказ с указанием одного цвета'

    @allure.title('Успешное оформление заказа с указанием обоих цветов')
    def test_successful_order_with_both_colors(self, delete_order_after_test):
        order = get_order_data(['BLACK', 'GREY'])
        data = json.dumps({
            'firstName': order[0],
            'lastName': order[1],
            'address': order[2],
            'metroStation': order[3],
            'phone': order[4],
            'rentTime': order[5],
            'deliveryDate': order[6],
            'comment': order[7],
            'color': order[8]
        })
        response = send_post_request(Endpoints.ORDER, data, 'Отправляем запрос на создание заказа')
        delete_order_after_test.append(response.json()['track'])

        assert response.status_code == 201, 'Не удалось создать заказ с указанием обоих цветов'

    @allure.title('Успешное оформление заказа без указания цвета')
    def test_successful_with_no_color(self, delete_order_after_test):
        order = get_order_data()
        data = json.dumps({
            'firstName': order[0],
            'lastName': order[1],
            'address': order[2],
            'metroStation': order[3],
            'phone': order[4],
            'rentTime': order[5],
            'deliveryDate': order[6],
            'comment': order[7],
            'color': order[8]
        })
        response = send_post_request(Endpoints.ORDER, data, 'Отправляем запрос на создание заказа')
        delete_order_after_test.append(response.json()['track'])

        assert response.status_code == 201, 'Не удалось создать заказ без указания цвета'

    @allure.title('Тело ответа содержит поле "track"')
    def test_respons_body_contains_track(self, delete_order_after_test):
        order = get_order_data(['BLACK'])
        data = json.dumps({
            'firstName': order[0],
            'lastName': order[1],
            'address': order[2],
            'metroStation': order[3],
            'phone': order[4],
            'rentTime': order[5],
            'deliveryDate': order[6],
            'comment': order[7],
            'color': order[8]
        })
        response = send_post_request(Endpoints.ORDER, data, 'Отправляем запрос на создание заказа')
        delete_order_after_test.append(response.json()['track'])

        assert response.status_code == 201 and 'track' in response.json(), 'Не удалось создать заказ без указания цвета'
