
class AdData:

    initial_ad = {
        "name": "Салат Оливье",
        "category": "Хобби",
        "condition": "Новый",
        "city": "Москва",
        "description": "Оливье — закусочный салат русской кухни из отварных корнеплодов, солёных огурцов, яиц с мясом или варёной колбасой в майонезной заправке.",
        "price": "1234"
    }

    updated_ad = {
        "name": "Салат Оливье",
        "category": "Хобби",
        "condition": "Новый",
        "city": "Москва",
        "description": "Оливье — закусочный салат русской кухни из отварных корнеплодов, солёных огурцов, яиц с мясом или варёной колбасой в майонезной заправке.",
        "price": "1234",
        "images": ('salad.jpeg', open('assets/salad.jpeg', 'rb'), 'image/jpeg')
    }

class ErrorMessages:

    existing_user = "Почта уже используется"
    not_your_ad = "Оффер не найден или у вас нет прав на его редактирование"

class ResponseCodes:
    
    forbidden = 403
    ok = 200 # ad updated / ad deleted
    created = 201 # user created / user login / ad created 
    unauthorised = 401
    bad_request = 400

class ConfirmationMessage:
    
    ad_removed = "Объявление удалено успешно"
    
    