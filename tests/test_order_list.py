import allure
import requests

from endpoints import Endpoints


class TestOrderList:
    ENDPOINT = f'{Endpoints.URL}/{Endpoints.ORDER}'

    @allure.title('Tело ответа содержит список заказов')
    def test_request_return_order_list(self):
        response = requests.get(self.ENDPOINT)
        
        assert 'orders' in response.json(), 'В теле ответа нет списка заказов'
