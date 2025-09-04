import pytest
from helpers import UserRandomData
from methods.user_methods import UserMethods
from methods.ad_methods import AdMethods
from data import AdData


@pytest.fixture
def user():
    payload = UserRandomData.create_user_data()
    UserMethods.user_create(payload)
    return payload

@pytest.fixture
def user_token():
    payload = UserRandomData.create_user_data()
    _, response = UserMethods.user_create(payload)
    bearer_token = f'Bearer {response["access_token"]["access_token"]}'
    return bearer_token

@pytest.fixture
def ad_created(user_token):
    bearer_token = user_token
    _, response = AdMethods.ad_create(bearer_token, AdData.initial_ad)
    ad_id = response["id"]
    return bearer_token, ad_id

@pytest.fixture
def ad_created_diff_user():
    payload = UserRandomData.create_user_data()
    _, response = UserMethods.user_create(payload)
    bearer_token = f'Bearer {response["access_token"]["access_token"]}'
    _, new_response = AdMethods.ad_create(bearer_token, AdData.initial_ad)
    ad_id = new_response["id"]
    return ad_id