# Телефонная книга
phone_book = {}

# Добавление контактов
phone_book["Иван Петров"] = {
    "phone": "+7-123-456-78-90",
    "email": "ivan@email.com",
    "group": "Друзья"
}
phone_book["Анна Смирнова"] = {
    "phone": "+7-987-654-32-10",
    "email": "anna@email.com",
    "group": "Работа"
}
phone_book["Петр Сидоров"] = {
    "phone": "+7-555-123-45-67",
    "email": "petr@email.com",
    "group": "Друзья"
}
phone_book["Мария Иванова"] = {
    "phone": "+7-777-888-99-00",
    "email": "maria@email.com",
    "group": "Семья"
}

# 1. Поиск по имени
search_name = "Анна Смирнова"
if search_name in phone_book:
    contact = phone_book[search_name]
    print(f"Найден контакт: {search_name}")
    print(f"  Телефон: {contact['phone']}")
    print(f"  Email: {contact['email']}")
    print(f"  Группа: {contact['group']}")
else:
    print(f"Контакт {search_name} не найден")
print()

# 2. Вывод всех контактов из группы "Друзья"
group_name = "Друзья"
print(f"Контакты в группе '{group_name}':")
# Используем генератор словаря
friends = {name: info for name, info in phone_book.items() if info["group"] == group_name}
for name, info in friends.items():
    print(f"  {name}: {info['phone']}, {info['email']}")
print()

# 3. Удаление контакта
delete_name = "Петр Сидоров"
if delete_name in phone_book:
    del phone_book[delete_name]
    print(f"Контакт {delete_name} удален")
else:
    print(f"Контакт {delete_name} не найден")
print()

# 4. Проверка после удаления
print("Все контакты после удаления:")
for name, info in phone_book.items():
    print(f"  {name}: {info['group']}")


#2
# Исходные данные
students = [
    {"name": "Иван", "grades": [4, 5, 3, 5, 4]},
    {"name": "Анна", "grades": [5, 5, 5, 4, 5]},
    {"name": "Петр", "grades": [3, 3, 4, 3, 4]},
    {"name": "Мария", "grades": [5, 4, 5, 5, 5]}
]

# Создаем итоговый словарь с помощью генератора словаря
result = {
    student["name"]: {
        "средний балл": round(sum(student["grades"]) / len(student["grades"]), 2),
        "максимальная оценка": max(student["grades"]),
        "минимальная оценка": min(student["grades"]),
        "количество пятерок": student["grades"].count(5)
    }
    for student in students
}

# Вывод результатов
print("Анализ успеваемости студентов:")
for name, stats in result.items():
    print(f"\n{name}:")
    for key, value in stats.items():
        print(f"  {key}: {value}")


    #3
    # Исходные данные
    inventory = {
        "фрукты": {
            "яблоки": {"price": 80, "quantity": 50},
            "бананы": {"price": 60, "quantity": 30},
            "апельсины": {"price": 90, "quantity": 25}
        },
        "овощи": {
            "картофель": {"price": 40, "quantity": 100},
            "морковь": {"price": 35, "quantity": 70},
            "лук": {"price": 30, "quantity": 80}
        },
        "напитки": {
            "вода": {"price": 25, "quantity": 200},
            "сок": {"price": 70, "quantity": 45},
            "лимонад": {"price": 55, "quantity": 60}
        }
    }

    # 1. Добавление нового товара
    inventory["фрукты"]["груши"] = {"price": 85, "quantity": 40}
    print("Добавлен новый товар: груши")

    # 2. Обновление цены
    inventory["овощи"]["картофель"]["price"] = 45
    print("Обновлена цена картофеля")

    # 3. Списание товара (продажа)
    product_category = "фрукты"
    product_name = "яблоки"
    sell_quantity = 10

    if product_name in inventory[product_category]:
        current_qty = inventory[product_category][product_name]["quantity"]
        if current_qty >= sell_quantity:
            inventory[product_category][product_name]["quantity"] -= sell_quantity
            print(
                f"Продано {sell_quantity} {product_name}. Осталось: {inventory[product_category][product_name]['quantity']}")
        else:
            print(f"Недостаточно товара. В наличии: {current_qty}")
    else:
        print(f"Товар {product_name} не найден")
    print()

    # 4. Анализ инвентаря с помощью генераторов словарей

    # Общая стоимость товаров по категориям
    category_value = {
        category: sum(item["price"] * item["quantity"] for item in products.values())
        for category, products in inventory.items()
    }

    print("Общая стоимость товаров по категориям:")
    for category, value in category_value.items():
        print(f"  {category}: {value} руб.")
    print()

    # Товары с количеством меньше 50 (нужно пополнить)
    low_stock = {
        f"{category} - {product}": info
        for category, products in inventory.items()
        for product, info in products.items()
        if info["quantity"] < 50
    }

    print("Товары, которые нужно пополнить (количество < 50):")
    for product, info in low_stock.items():
        print(f"  {product}: {info['quantity']} шт.")
    print()

    # 5. Вывод полного инвентаря
    print("Полный инвентарь магазина:")
    for category, products in inventory.items():
        print(f"\n{category.upper()}:")
        for product, info in products.items():
            print(f"  {product}: {info['price']} руб./шт., {info['quantity']} шт.")

#4
# 1. Из списка слов создайте словарь {слово: длина_слова}
words = ["яблоко", "груша", "апельсин", "банан", "мандарин", "киви"]
word_length = {word: len(word) for word in words}
print("1. Словарь слов и их длин:")
print(word_length)
print()

# 2. Из двух списков создайте словарь (один список - ключи, другой - значения)
keys = ["имя", "возраст", "город", "профессия"]
values = ["Анна", 25, "Москва", "программист"]
dictionary = {keys[i]: values[i] for i in range(len(keys))}
print("2. Словарь из двух списков:")
print(dictionary)
print()

# 3. Из текста создайте словарь частоты символов
text = "пример текста для подсчета символов"
clean_text = text.replace(" ", "").lower()
char_frequency = {char: clean_text.count(char) for char in set(clean_text)}
print("3. Частота символов в тексте:")
print(char_frequency)
print()

# 4. Инвертируйте полученный словарь частоты
inverted_frequency = {}
for char, freq in char_frequency.items():
    if freq not in inverted_frequency:
        inverted_frequency[freq] = [char]
    else:
        inverted_frequency[freq].append(char)
print("4. Инвертированный словарь частоты (частота -> список символов):")
print(inverted_frequency)

