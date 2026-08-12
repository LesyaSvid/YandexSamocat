# Импортируем модуль configuration с настройкам подключения и путь к документации
import configuration

# Импортируем модуль requests, который предназначен для отправки HTTP-запросов
# Это популярная библиотека, которая позволяет взаимодействовать с веб-сервисами
import requests

# create_order - функция создания заказ
def create_order(order_body):
    return requests.post(configuration.URL_SERVICE + configuration.POST_ORDER,
                         json=order_body)

# order_info - функция возвращает информацию о заказе по его номеру
def order_info(track_id):
    return requests.get(configuration.URL_SERVICE + configuration.TRACK_ORDER + str(track_id))