import allure
import pytest
from methods.ad_methods import AdMethods
from data import ResponseCodes, ErrorMessages, AdData, ConfirmationMessage


class TestAd:

    @allure.title('Позитивный сценарий создания Объявления.')
    @allure.description('Используя верные данные, выполняем создание Объявления.')
    @pytest.mark.parametrize("payload", [(AdData.initial_ad)])
    def test_create_add_authorized_true(self, user_token, payload):
        bearer_token = user_token
        ad_name = payload["name"]
        status_code, response = AdMethods.ad_create(bearer_token, payload)
        assert status_code == ResponseCodes.created and response["name"] == ad_name

    @allure.title('Позитивный сценарий обновления Объявления.')
    @allure.description('Используя верные данные, выполняем обновление Объявления.')
    def test_update_existing_ad_authorized_true(self, ad_created):
        bearer_token, ad_id = ad_created
        status_code, response = AdMethods.ad_update(bearer_token, AdData.updated_ad, ad_id)
        assert status_code == ResponseCodes.ok and response["id"] == ad_id

    @allure.title('негативный сценарий обновления Объявления.')
    @allure.description('Используя данные другого пользователя, пытаемся обновить Объявление.')
    def test_update_existing_ad_unauthorized_false(self, user_token, ad_created_diff_user):
        bearer_token = user_token
        ad_id = ad_created_diff_user
        status_code, response = AdMethods.ad_update(bearer_token, AdData.updated_ad, ad_id)
        assert status_code == ResponseCodes.unauthorised and response["message"] == ErrorMessages.not_your_ad

    @allure.title('Позитивный сценарий удаления Объявления.')
    @allure.description('Выполняем удаление Объявления.')
    def test_delete_add_authorized_true(self, ad_created):
        bearer_token, ad_id = ad_created
        status_code, response = AdMethods.ad_delete(bearer_token, ad_id)
        assert status_code == ResponseCodes.ok and response["message"] == ConfirmationMessage.ad_removed