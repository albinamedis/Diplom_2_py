import requests
import allure
from data import BASE_URL_ORDER

class OrderMethods:

    @allure.step("Создание заказа")
    def post_create_orders(self, ingredients, token = None):
        headers = {}
        if token:
            headers['Authorization'] = token
        response = requests.post(f"{BASE_URL_ORDER}orders", json = ingredients, headers=headers)
        return response

    @allure.step("Получение списка заказов пользователя")
    def get_orders_user(self, token = None):
        headers = {}
        if token:
            headers['Authorization'] = token
        response = requests.get(f"{BASE_URL_ORDER}orders", headers=headers)
        return response
    