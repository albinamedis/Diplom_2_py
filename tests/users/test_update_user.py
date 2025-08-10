import pytest
import allure
from methods.auth_methods import AuthMethods
from data import old_token, new_name, new_password


class TestUpdateUser:

    @pytest.mark.parametrize('field, value', [
    ('name', 'new_name'),
    ('email', None),
    ('password', 'new_password')
    ])
    @allure.title('Изменить имя/логин/пароль пользователя (пользователь авторизован)')
    def test_update_data_with_login_success(self, auth_methods, create_and_auth_user, field, value, email ):
        token = create_and_auth_user
        if field == 'email':
            value = email
        payload = {field: value}
        response = auth_methods.patch_update_user(token, payload)
        assert response.status_code == 200 and response.json()['success'] == True


    @pytest.mark.parametrize('field, value', [
    ('name', 'new_name'),
    ('email', None),
    ('password', 'new_password')
    ])
    @allure.title('Изменить имя/логин/пароль пользователя (пользователь не авторизован)')
    def test_update_data_without_auth(self, auth_methods, create_user, field, value, email):
        token = create_user
        if field == 'email':
            value = email
        payload = {field: value}
        response = auth_methods.patch_update_user(token, payload)
        assert response.status_code == 200 and response.json()['success'] == True


    @pytest.mark.parametrize('field, value', [
    ('name', 'new_name'),
    ('email', None),
    ('password', 'new_password')
    ])
    @allure.title('Изменить имя/логин/пароль пользователя без токена')
    def test_update_data_without_token(self, auth_methods, create_user, field, value, email):
        if field == 'email':
            value = email
        payload = {field: value}
        response = auth_methods.patch_update_user(old_token, payload)
        assert response.status_code == 403 and response.json()['success'] == False
