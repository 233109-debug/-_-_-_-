import json
import os
from datetime import datetime, timedelta

FILE_NAME = "events.json"


def load_events():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r", encoding="utf-8") as file:
                return json.load(file)
        except:
            return []
    return []


def save_events(events):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(events, file, ensure_ascii=False, indent=4)


def show_help():
    print("\nДоступні команди:")
    print("допомога")
    print("додати подію")
    print("показати події")
    print("події на тиждень")
    print("події на дату")
    print("події за період")
    print("події за категорією")
    print("події на сьогодні")
    print("події на завтра")
    print("найближча подія")
    print("редагувати подію")
    print("видалити подію")
    print("вийти")


def show_events(events):
    if not events:
        print("Список подій порожній.")
        return

    for i, event in enumerate(events, start=1):
        print(
            f"{i}. {event['name']} | "
            f"{event['date']} {event['time']} | "
            f"{event['category']} | "
            f"{event['duration']} хв."
        )


def check_conflict(events, date, time):
    for event in events:
        if event["date"] == date and event["time"] == time:
            return True
    return False


def add_event(events):
    print("\n=== Додавання події ===")

    name = input("Назва: ")
    date = input("Дата (YYYY-MM-DD): ")
    time = input("Час (HH:MM): ")
    category = input("Категорія/опис: ")

    duration = input("Тривалість у хвилинах: ")

    try:
        duration = int(duration)
    except ValueError:
        duration = 60

    if check_conflict(events, date, time):
        print("Увага! Виявлено конфлікт у розкладі.")

    event = {
        "name": name,
        "date": date,
        "time": time,
        "category": category,
        "duration": duration
    }

    events.append(event)
    save_events(events)

    print("Подію успішно додано.")


def events_this_week(events):
    print("\n=== Події на тиждень ===")

    today = datetime.now().date()
    week_end = today + timedelta(days=7)

    found = False

    for event in events:
        event_date = datetime.strptime(
            event["date"],
            "%Y-%m-%d"
        ).date()

        if today <= event_date <= week_end:
            print(event)
            found = True

    if not found:
        print("Подій на цей тиждень немає.")


def events_on_date(events):
    date = input("Введіть дату (YYYY-MM-DD): ")

    found = False

    for event in events:
        if event["date"] == date:
            print(event)
            found = True

    if not found:
        print("Подій не знайдено.")


def events_between(events):
    start_date = input("Початкова дата (YYYY-MM-DD): ")
    end_date = input("Кінцева дата (YYYY-MM-DD): ")

    start = datetime.strptime(start_date, "%Y-%m-%d").date()
    end = datetime.strptime(end_date, "%Y-%m-%d").date()

    found = False

    for event in events:
        current = datetime.strptime(
            event["date"],
            "%Y-%m-%d"
        ).date()

        if start <= current <= end:
            print(event)
            found = True

    if not found:
        print("Подій не знайдено.")


def events_by_category(events):
    category = input("Введіть категорію: ").lower()

    found = False

    for event in events:
        if event["category"].lower() == category:
            print(event)
            found = True

    if not found:
        print("Подій не знайдено.")


def events_today(events):
    today = datetime.now().strftime("%Y-%m-%d")

    found = False

    for event in events:
        if event["date"] == today:
            print(event)
            found = True

    if not found:
        print("На сьогодні подій немає.")


def events_tomorrow(events):
    tomorrow = (
        datetime.now() + timedelta(days=1)
    ).strftime("%Y-%m-%d")

    found = False

    for event in events:
        if event["date"] == tomorrow:
            print(event)
            found = True

    if not found:
        print("На завтра подій немає.")


def nearest_event(events):
    now = datetime.now()

    future_events = []

    for event in events:
        try:
            event_datetime = datetime.strptime(
                event["date"] + " " + event["time"],
                "%Y-%m-%d %H:%M"
            )

            if event_datetime >= now:
                future_events.append((event_datetime, event))

        except:
            pass

    if not future_events:
        print("Майбутніх подій немає.")
        return

    nearest = min(future_events, key=lambda x: x[0])

    print("Найближча подія:")
    print(nearest[1])


def edit_event(events):
    show_events(events)

    if not events:
        return

    try:
        index = int(input("Номер події: ")) - 1

        if index < 0 or index >= len(events):
            print("Невірний номер.")
            return

        events[index]["name"] = input("Нова назва: ")
        events[index]["date"] = input("Нова дата: ")
        events[index]["time"] = input("Новий час: ")
        events[index]["category"] = input("Нова категорія: ")

        save_events(events)

        print("Подію змінено.")

    except ValueError:
        print("Помилка введення.")


def delete_event(events):
    show_events(events)

    if not events:
        return

    try:
        index = int(input("Номер події: ")) - 1

        if index < 0 or index >= len(events):
            print("Невірний номер.")
            return

        deleted = events.pop(index)

        save_events(events)

        print("Видалено:", deleted["name"])

    except ValueError:
        print("Помилка введення.")


def main():
    events = load_events()

    print("===================================")
    print(" Вітаю! Я бот-організатор подій ")
    print("===================================")

    show_help()

    while True:
        command = input("\nВведіть команду: ").lower()

        if command == "допомога":
            show_help()

        elif command == "додати подію":
            add_event(events)

        elif command == "показати події":
            show_events(events)

        elif command == "події на тиждень":
            events_this_week(events)

        elif command == "події на дату":
            events_on_date(events)

        elif command == "події за період":
            events_between(events)

        elif command == "події за категорією":
            events_by_category(events)

        elif command == "події на сьогодні":
            events_today(events)

        elif command == "події на завтра":
            events_tomorrow(events)

        elif command == "найближча подія":
            nearest_event(events)

        elif command == "редагувати подію":
            edit_event(events)

        elif command == "видалити подію":
            delete_event(events)

        elif command == "вийти":
            print("До побачення!")
            break

        else:
            print("Невідома команда. Введіть 'допомога'.")


if __name__ == "__main__":
    main()