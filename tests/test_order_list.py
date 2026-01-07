import allure

from endpoints import Endpoints
from helpers import send_get_request


class TestOrderList:
    @allure.title('Tело ответа содержит список заказов')
    def test_request_return_order_list(self):
        response = send_get_request(Endpoints.ORDER, 'Отправляем запрос на получение списка заказов')
        
        assert response.status_code == 200 and 'orders' in response.json(), 'В теле ответа нет списка заказов'
