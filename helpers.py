import random
import string


class GenUsers:

    # Генерация рандомного email
    def email(self):
        email = f"{self.generate_random_string(10)}@yandex.ru"
        return email

    # Генерация рандомного пароля
    def password(self):
        password = self.generate_random_string(10)
        return password

    # Генерация рандомного имени
    def name(self):
        name = self.generate_random_string(10)
        return name

    # метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
    def generate_random_string(self, length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string
