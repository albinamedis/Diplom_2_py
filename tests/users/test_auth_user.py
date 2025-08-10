import pytest
import allure
from methods.auth_methods import AuthMethods


class TestAuth:

    @allure.title('Авторизоваться под существующим пользователем')
    def test_login_user_success(self, auth_methods, email, password, name, delete_user):
        payload = {"email": email, "password": password,"name": name}
        response = auth_methods.post_register(payload)
        param = {"email": email, "password": password}
        response2 = auth_methods.post_login(param)
        assert response2.status_code == 200 and response2.json()['success'] == True
        delete_user(response.json()['accessToken'])

    @allure.title('Авторизоваться с неверным паролем')
    def test_login_enother_password(self, auth_methods, email, password, name, delete_user):
        payload = {"email": email, "password": password,"name": name}
        response = auth_methods.post_register(payload)
        param = {"email": email, "password": "password"}
        response2 = auth_methods.post_login(param)
        assert response2.status_code == 401 and response2.json()['success'] == False
        delete_user(response.json()['accessToken'])

    @allure.title('Авторизоваться с неверным логином')
    def test_login_enother_email(self, auth_methods, email, password, name, delete_user):
        payload = {"email": email, "password": password,"name": name}
        response = auth_methods.post_register(payload)
        param = {"email": "test", "password": password}
        response2 = auth_methods.post_login(param)
        assert response2.status_code == 401 and response2.json()['success'] == False
        delete_user(response.json()['accessToken']) 