import pytest
from methods.auth_methods import AuthMethods
from methods.order_methods import OrderMethods
from helpers import GenUsers

@pytest.fixture
def gen():
    return GenUsers()

@pytest.fixture
def auth_methods():
    return AuthMethods()

@pytest.fixture
def order_methods():
    return OrderMethods()

# Удалить пользователя
@pytest.fixture
def delete_user(auth_methods):
    def _delete(user_token):
        auth_methods.delete_user(user_token)
    return _delete

# Создать нового пользователя
@pytest.fixture
def create_user(auth_methods, delete_user, gen):
    email = gen.email()
    password = gen.password()
    name = gen.name()
    payload = {"email": email, "password": password, "name": name}
    response = auth_methods.post_register(payload)
    token = response.json()['accessToken']
    yield token, email, password
    delete_user(token)

# Создать нового пользователя и авторизоваться
@pytest.fixture
def create_and_auth_user(auth_methods, create_user):
    token, email, password = create_user
    param = {"email": email, "password": password}
    response = auth_methods.post_login(param)
    token = response.json()['accessToken']
    yield token 
