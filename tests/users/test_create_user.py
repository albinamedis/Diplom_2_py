import pytest
import allure
from methods.auth_methods import AuthMethods


class TestRegister:

    @allure.title('Создание нового пользователя')
    def test_create_user(self, auth_methods, email, password, name, delete_user):
        payload = {"email": email, "password": password,"name": name}
        response = auth_methods.post_register(payload)
        assert response.status_code == 200 and response.json()['success'] == True
        delete_user(response.json()['accessToken'])

    @allure.title('Создание двух одинаковых пользователей')
    def test_create_user_dublicate(self, auth_methods, email, password, name, delete_user):
        payload = {"email": email, "password": password,"name": name}
        response1 = auth_methods.post_register(payload)
        token = response1.json()['accessToken']
        response = auth_methods.post_register(payload)
        assert response.status_code == 403 and response.json()['success'] == False
        delete_user(token)

    @allure.title('Создание пользователя без email')
    def test_create_user_without_email(self, auth_methods, password, name):
        payload = {"password": password,"name": name}
        response = auth_methods.post_register(payload)
        assert response.status_code == 403 and response.json()['success'] == False

    @allure.title('Создание пользователя без пароля')
    def test_create_user_without_password(self, auth_methods, email, name):
        payload = {"email": email, "name": name}
        response = auth_methods.post_register(payload)
        assert response.status_code == 403 and response.json()['success'] == False

    @allure.title('Создание пользователя без имени')
    def test_create_user_without_name(self, auth_methods, email, password):
        payload = {"email": email, "password": password}
        response = auth_methods.post_register(payload)
        assert response.status_code == 403 and response.json()['success'] == False