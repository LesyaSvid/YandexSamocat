# Ляйсан Свидовская, 45-я когорта — Финальный проект. Инженер по тестированию плюс

# Импортируем модуль с функциями
import sender_stand_request

# Импортируем модуль с данными
import data

def test_order_info():
    # в переменную track сохраняем номер созданного заказа и далее используем в запросе информации
    track = sender_stand_request.create_order(data.order_body).json()['track']
    # запрос на получение заказа по треку заказа
    info = sender_stand_request.order_info(track)
    # Проверить, что код ответа равен 200
    assert info.status_code == 200

