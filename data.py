BASE_URL = 'https://stellarburgers.nomoreparties.site/api/'

old_token = "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6IjY4OTRmZmIzOWVkMjgwMDAxYjY3MzRjMyIsImlhdCI6MTc1NDgzMjIyNywiZXhwIjoxNzU0ODMzNDI3fQ.cK35KY2kma8mXNqa9EOEzq6t6pap9aM91-ZzauqtUDc"
new_name = {"name": "new_name"}
new_password = {"password": "new_password"}

ingredients_success = {"ingredients": ["61c0c5a71d1f82001bdaaa6d","61c0c5a71d1f82001bdaaa70"]}
ingredients_zero = {"ingredients": []}
ingredients_error = {"ingredients": ["60d3b41abdacab0026a733c6"]}

result_ingredients_error = 'One or more ids provided are incorrect'
result_ingredients_zero = 'Ingredient ids must be provided'

message_code_401 = 'You should be authorised'

message_code_401_enother_password_or_login = 'email or password are incorrect'
user_already_exists = 'User already exists'
not_email_password_name = 'Email, password and name are required fields'
without_token = 'jwt expired'