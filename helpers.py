import random
import string


class UserRandomData:

    @staticmethod
    def create_user_data():
        email = UserRandomData.user_email()
        password = UserRandomData.user_pwd()

        payload = {
            "email": email,
            "password": password
        }
        return payload
    
    @staticmethod
    def user_email():
        domain = 'qa.com'
        prefix = ''.join(random.choices(string.ascii_letters + string.digits, k = random.choice(range(15, 25))))
        return f'{prefix}@{domain}'
    
    @staticmethod
    def user_pwd():
        return ''.join(random.choices(string.ascii_letters + string.digits + string.punctuation, k = random.choice(range(7, 25))))
