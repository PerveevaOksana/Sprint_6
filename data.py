from datetime import datetime, timedelta

# дата доставки: завтрашний день в формате ДД.ММ.ГГГГ
RENTAL_DATE = (datetime.now() + timedelta(days=1)).strftime("%d.%m.%Y")

# два набора данных для позитивного сценария заказа
ORDER_DATA = [
    {
        "first_name": "Оксана",
        "last_name": "Первеева",
        "address": "ул. Ленина, д. 5",
        "metro": "Черкизовская",
        "phone": "89991234567",
        "duration_index": 1,       # 1 — «сутки», 2 — «двое суток»
        "color": "black",          # id чекбокса: black или grey
        "comment": "Позвоните за полчаса до доставки",
    },
    {
        "first_name": "Иван",
        "last_name": "Петров",
        "address": "ул. Гагарина, д. 12",
        "metro": "Сокольники",
        "phone": "89151112233",
        "duration_index": 2,
        "color": "grey",
        "comment": "Оставьте у входа",
    },
]
