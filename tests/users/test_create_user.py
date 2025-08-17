import pytest
import allure
from data import user_already_exists, not_email_password_name


class TestRegister:

    @allure.title('Создание нового пользователя')
    def test_create_user(self, auth_methods, gen, delete_user):
        payload = {"email": gen.email(), "password": gen.password(),"name": gen.name()}
        response = auth_methods.post_register(payload)
        assert response.status_code == 200 and response.json()['success'] == True
        delete_user(response.json()['accessToken'])

    @allure.title('Создание двух одинаковых пользователей')
    def test_create_user_dublicate(self, auth_methods, gen, delete_user):
        payload = {"email": gen.email(), "password": gen.password(),"name": gen.name()}
        response1 = auth_methods.post_register(payload)
        token = response1.json()['accessToken']
        response = auth_methods.post_register(payload)
        assert response.status_code == 403 and response.json()['success'] == False
        assert response.json()['message'] == user_already_exists
        delete_user(token)

    @allure.title('Создание пользователя без email')
    def test_create_user_without_email(self, auth_methods, gen):
        payload = {"password": gen.password(),"name": gen.name()}
        response = auth_methods.post_register(payload)
        assert response.status_code == 403 and response.json()['success'] == False
        assert response.json()['message'] == not_email_password_name

    @allure.title('Создание пользователя без пароля')
    def test_create_user_without_password(self, auth_methods, gen):
        payload = {"email": gen.email(), "name": gen.name()}
        response = auth_methods.post_register(payload)
        assert response.status_code == 403 and response.json()['success'] == False
        assert response.json()['message'] == not_email_password_name

    @allure.title('Создание пользователя без имени')
    def test_create_user_without_name(self, auth_methods, gen):
        payload = {"email": gen.email(), "password": gen.password()}
        response = auth_methods.post_register(payload)
        assert response.status_code == 403 and response.json()['success'] == False
        assert response.json()['message'] == not_email_password_name