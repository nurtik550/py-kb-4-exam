# halls.py
# Student №2 — Halls
# Модуль управления кинозалами для Cinema Management System.


def add_hall(halls):
    """Добавляет новый кинозал в список halls."""
    print("\n=== Добавление кинозала ===")

    name = input("Введите название зала: ").strip()
    while not name:
        print("Ошибка: название зала не должно быть пустым.")
        name = input("Введите название зала: ").strip()

    while True:
        try:
            rows = int(input("Введите количество рядов: "))
            if rows > 0:
                break
            print("Ошибка: количество рядов должно быть положительным числом.")
        except ValueError:
            print("Ошибка: введите целое число.")

    while True:
        try:
            seats_per_row = int(input("Введите количество мест в каждом ряду: "))
            if seats_per_row > 0:
                break
            print("Ошибка: количество мест должно быть положительным числом.")
        except ValueError:
            print("Ошибка: введите целое число.")

    hall_id = max((hall["id"] for hall in halls), default=0) + 1

    hall = {
        "id": hall_id,
        "name": name,
        "rows": rows,
        "seats_per_row": seats_per_row
    }

    halls.append(hall)
    print(f'Кинозал "{name}" успешно добавлен.')
    print(f"Вместимость: {rows * seats_per_row} мест.")


def show_halls(halls):
    """Показывает все кинозалы и их вместимость."""
    print("\n=== Список кинозалов ===")

    if not halls:
        print("Кинозалов пока нет.")
        return

    for hall in halls:
        capacity = hall["rows"] * hall["seats_per_row"]
        print(
            f'ID: {hall["id"]} | '
            f'Название: {hall["name"]} | '
            f'Рядов: {hall["rows"]} | '
            f'Мест в ряду: {hall["seats_per_row"]} | '
            f'Вместимость: {capacity} мест'
        )
