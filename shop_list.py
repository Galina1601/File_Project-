def read_cook_book(file_path):
    """
    Читает файл с рецептами и возвращает словарь cook_book
    (та же функция, что и в задании 1)
    """
    cook_book = {}

    with open(file_path, 'r', encoding='utf-8') as file:
        lines = [line.strip() for line in file if line.strip()]

    i = 0
    while i < len(lines):
        dish_name = lines[i]
        i += 1
        ingredients_count = int(lines[i])
        i += 1

        ingredients = []
        for _ in range(ingredients_count):
            ingredient_data = lines[i].split('|')
            ingredient = {
                'ingredient_name': ingredient_data[0].strip(),
                'quantity': int(ingredient_data[1].strip()),
                'measure': ingredient_data[2].strip()
            }
            ingredients.append(ingredient)
            i += 1

        cook_book[dish_name] = ingredients

    return cook_book


def get_shop_list_by_dishes(dishes, person_count, cook_book):
    """
    Возвращает словарь с ингредиентами для указанных блюд

    Аргументы:
        dishes (list): список названий блюд
        person_count (int): количество персон
        cook_book (dict): словарь с рецептами

    Возвращает:
        dict: словарь ингредиентов с количеством
    """
    shop_list = {}

    # Перебираем каждое блюдо из списка
    for dish in dishes:
        # Проверяем, есть ли такое блюдо в книге
        if dish in cook_book:
            # Перебираем ингредиенты этого блюда
            for ingredient in cook_book[dish]:
                name = ingredient['ingredient_name']
                # Умножаем количество на число персон
                quantity = ingredient['quantity'] * person_count
                measure = ingredient['measure']

                # Если ингредиент уже есть в списке - добавляем количество
                if name in shop_list:
                    shop_list[name]['quantity'] += quantity
                else:
                    # Если нет - создаем новую запись
                    shop_list[name] = {
                        'measure': measure,
                        'quantity': quantity
                    }

    return shop_list


def main():
    """
    Главная функция для демонстрации работы
    """
    print("=" * 50)
    print("ЗАДАЧА №2: Расчет ингредиентов")
    print("=" * 50)

    # Сначала читаем кулинарную книгу
    cook_book = read_cook_book('recipes.txt')

    # Задаем параметры для расчета
    dishes_to_cook = ['Запеченный картофель', 'Омлет']
    persons = 2

    # Получаем список покупок
    shop_list = get_shop_list_by_dishes(dishes_to_cook, persons, cook_book)

    # Выводим результат
    print(f"\nДля приготовления {dishes_to_cook} на {persons} персон нужно:")
    print("-" * 40)
    for ingredient, details in shop_list.items():
        print(f"{ingredient}: {details['quantity']} {details['measure']}")

    # Проверка соответствия примеру из задания
    print("\n" + "-" * 40)
    print("Проверка (должно совпадать с примером):")
    print(shop_list)


if __name__ == "__main__":
    main()