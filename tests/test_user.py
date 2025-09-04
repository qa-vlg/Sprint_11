import allure
import pytest
from helpers import UserRandomData
from data import ResponseCodes, ErrorMessages
from methods.user_methods import UserMethods


class TestUser:

    @allure.title('Позитивный сценарий создания Пользователя.')
    @allure.description('Используя верные данные, выполняем создание Пользователя.')
    def test_create_unique_user_true(self):
        payload = UserRandomData.create_user_data()
        email = payload["email"]
        status_code, response = UserMethods.user_create(payload)
        assert status_code == ResponseCodes.created and email == response["user"]["email"]

    @allure.title('Негативный сценарий создания существующего Пользователя.')
    @allure.description('Используя данные существующего Пользователя, пытаемся создать нового Пользователя.')
    def test_create_existing_user_false(self, user):
        payload = user
        status_code, response = UserMethods.user_create(payload)
        assert status_code == ResponseCodes.bad_request and response["message"] == ErrorMessages.existing_user

    @allure.title('Позитивный сценарий логина существующего Пользователя.')
    @allure.description('Используя верные данные, выполняем логин существующего Пользователя.')
    def test_existing_user_login_true(self, user):
        payload = user
        status_code, response = UserMethods.user_login(payload)
        assert status_code == ResponseCodes.created and response["user"]["id"] is not None