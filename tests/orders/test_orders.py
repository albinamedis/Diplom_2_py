import pytest
import allure
from data import ingredients_success, ingredients_zero, ingredients_error, message_code_401, result_ingredients_error, result_ingredients_zero


class TestOrders:

    @allure.title('Создать заказ без авторизации')
    def test_create_order_without_login(self, order_methods):
        payload = {"ingredients": ["61c0c5a71d1f82001bdaaa6d","61c0c5a71d1f82001bdaaa70"]}
        response = order_methods.post_create_orders(payload, None)
        assert response.status_code == 200 and response.json()['success'] == True
    
    @allure.title('Создать заказ под авторизированным пользователем')
    def test_create_order_with_login(self, order_methods, create_and_auth_user):
        token = create_and_auth_user
        payload = {"ingredients": ["61c0c5a71d1f82001bdaaa6d","61c0c5a71d1f82001bdaaa70"]}
        response = order_methods.post_create_orders(payload, token)
        assert response.status_code == 200 and response.json()['success'] == True

    @pytest.mark.parametrize('ingredients, results_code, results_success, results_message', [
    (ingredients_success, 200, True, None),
    (ingredients_zero, 400, False, result_ingredients_zero),
    (ingredients_error, 400, False, result_ingredients_error)
    ])
    @allure.title('Создать заказ без авторизации с разным набором ингридиентов')
    def test_create_order_with_different_ingredients(self, order_methods, ingredients, results_code, results_success, results_message):
        payload = ingredients
        response = order_methods.post_create_orders(payload, None)
        assert response.status_code == results_code and response.json()['success'] == results_success
        assert response.json().get('message') == results_message

    @allure.title('Получить список заказов авторизованного пользователя')
    def test_get_orders_user_with_login(self, order_methods, create_and_auth_user):
        token = create_and_auth_user
        payload = ingredients_success
        order_methods.post_create_orders(payload, token)
        response = order_methods.get_orders_user(token)
        assert response.status_code == 200 and response.json()['success'] == True

    @allure.title('Получить список заказов не авторизованного пользователя')
    def test_get_orders_user_without_login(self, order_methods, create_and_auth_user):
        token = create_and_auth_user
        payload = ingredients_success
        order_methods.post_create_orders(payload, token)
        response = order_methods.get_orders_user(None)
        assert response.status_code == 401 and response.json()['success'] == False
        assert response.json()['message'] == message_code_401
