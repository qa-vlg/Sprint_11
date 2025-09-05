import requests
import allure
from endpoints import Urls
from json import JSONDecodeError
from requests_toolbelt import MultipartEncoder

class AdMethods:

    @staticmethod
    @allure.step('Создание обЪявления')
    def ad_create(bearer_token, payload):
        mp_encoder = MultipartEncoder(fields=payload)
        headers= {
            'Authorization': bearer_token,
            'Content-Type': mp_encoder.content_type
            }
        response = requests.post(Urls.AD_CREATE, headers=headers, data=mp_encoder)

        status_code = response.status_code
        try:
            formated_response = response.json()
        except JSONDecodeError:
            formated_response = response.text
        return status_code, formated_response
    
    @staticmethod
    @allure.step('Изменение обЪявления')
    def ad_update(bearer_token, payload, add_id):
        url = Urls.AD_EDIT + str(add_id)
        mp_encoder = MultipartEncoder(fields=payload)
        headers= {
            'Authorization': bearer_token,
            'Content-Type': mp_encoder.content_type
            }
        response = requests.patch(url, headers=headers, data=mp_encoder)
        status_code = response.status_code
        try:
            formated_response = response.json()
        except JSONDecodeError:
            formated_response = response.text
        return status_code, formated_response
    
    @staticmethod
    @allure.step('Удаление обЪявления')
    def ad_delete(bearer_token, add_id):
        url = Urls.AD_DELETE + str(add_id)
        headers = {
            "Authorization": bearer_token
            }
        response = requests.delete(url, headers=headers)
        status_code = response.status_code
        try:
            formated_response = response.json()
        except JSONDecodeError:
            formated_response = response.text
        return status_code, formated_response
    