import pytest
from methods.auth_methods import AuthMethods
from methods.order_methods import OrderMethods

@pytest.fixture
def auth_methods():
    return AuthMethods()

@pytest.fixture
def order_methods():
    return OrderMethods()

# Генерация рандомного email
@pytest.fixture
def email(auth_methods):
    email = f"{auth_methods.generate_random_string(10)}@yandex.ru"
    return email

# Генерация рандомного пароля
@pytest.fixture
def password(auth_methods):
    password = auth_methods.generate_random_string(10)
    return password

# Генерация рандомного имени
@pytest.fixture
def name(auth_methods):
    name = auth_methods.generate_random_string(10)
    return name

# Удалить пользователя
@pytest.fixture
def delete_user(auth_methods):
    def _delete(user_token):
        auth_methods.delete_user(user_token)
    return _delete

# Создать нового пользователя и авторизоваться
@pytest.fixture
def create_and_auth_user(auth_methods, email, password, name, delete_user):
    payload = {"email": email, "password": password, "name": name}
    auth_methods.post_register(payload)
    param = {"email": email, "password": password}
    response = auth_methods.post_login(param)
    token = response.json()['accessToken']
    yield token  
    delete_user(token)

# Создать нового пользователя
@pytest.fixture
def create_user(auth_methods, email, password, name, delete_user):
    payload = {"email": email, "password": password, "name": name}
    response = auth_methods.post_register(payload)
    token = response.json()['accessToken']
    yield token
    delete_user(token)
