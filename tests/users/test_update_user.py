import pytest
import allure
from data import old_token, without_token


class TestUpdateUser:

    @pytest.mark.parametrize('field, value', [
    ('name', 'new_name'),
    ('password', 'new_password')
    ])
    @allure.title('Изменить имя/логин/пароль пользователя (пользователь авторизован)')
    def test_update_data_with_login_success(self, auth_methods, create_and_auth_user, field, value):
        token = create_and_auth_user
        payload = {field: value}
        response = auth_methods.patch_update_user(token, payload)
        assert response.status_code == 200 and response.json()['success'] == True

    @allure.title('Изменить логин пользователя (пользователь авторизован)')
    def test_update_email_with_login_success(self, auth_methods, create_and_auth_user, gen):
        token = create_and_auth_user
        payload = {'email': gen.email()}
        response = auth_methods.patch_update_user(token, payload)
        assert response.status_code == 200 and response.json()['success'] == True


    @pytest.mark.parametrize('field, value', [
    ('name', 'new_name'),
    ('password', 'new_password')
    ])
    @allure.title('Изменить имя/пароль пользователя (пользователь не авторизован)')
    def test_update_data_without_auth(self, auth_methods, create_user, field, value):
        token, email, password = create_user
        payload = {field: value}
        response = auth_methods.patch_update_user(token, payload)
        assert response.status_code == 200 and response.json()['success'] == True

    @allure.title('Изменить логин пользователя (пользователь не авторизован)')
    def test_update_email_without_auth(self, auth_methods, create_user, gen):
        token, email, password = create_user
        payload = {'email': gen.email()}
        response = auth_methods.patch_update_user(token, payload)
        assert response.status_code == 200 and response.json()['success'] == True


    @pytest.mark.parametrize('field, value', [
    ('name', 'new_name'),
    ('password', 'new_password')
    ])
    @allure.title('Изменить имя/пароль пользователя без токена')
    def test_update_data_without_token(self, auth_methods, create_user, field, value):
        payload = {field: value}
        response = auth_methods.patch_update_user(old_token, payload)
        assert response.status_code == 403 and response.json()['success'] == False
        assert response.json()['message'] == without_token

    @allure.title('Изменить логинпользователя без токена')
    def test_update_email_without_token(self, auth_methods, create_user, gen):
        payload = {'email': gen.email()}
        response = auth_methods.patch_update_user(old_token, payload)
        assert response.status_code == 403 and response.json()['success'] == False
        assert response.json()['message'] == without_token
