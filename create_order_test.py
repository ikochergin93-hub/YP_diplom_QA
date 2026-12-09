# Иван Кочергин, 50-я когорта — Финальный проект. Инженер по тестированию плюс
import sender_stand_request


def test_create_order_and_get_by_track():

    # Создаём заказ
    response = sender_stand_request.post_new_order()

    # Сохраняем номер трека
    track = response.json()["track"]

    # Получаем заказ по треку
    response = sender_stand_request.get_order_by_track(track)

    # Проверяем получение заказа
    assert response.status_code == 200