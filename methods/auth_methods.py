import requests
import allure
from data import BASE_URL

class AuthMethods:

    @allure.step("Регистрация нового пользователя")
    def post_register(self, params):
        response = requests.post(f"{BASE_URL}auth/register", data = params)
        return response
    
    @allure.step("Удалить пользователя")
    def delete_user(self, token):
        response = requests.delete(f"{BASE_URL}auth/user", headers={'Authorization': token})
        return response
    
    @allure.step("Авторизация пользователя")
    def post_login(self, params):
        response = requests.post(f"{BASE_URL}auth/login", data = params)
        return response
    
    @allure.step("Изменения данных пользователя")
    def patch_update_user(self, token, params):
        response = requests.patch(f"{BASE_URL}auth/user", data = params, headers={'Authorization': token})
        return response
    