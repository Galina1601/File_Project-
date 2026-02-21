
def read_cook_book(file_name):
    """Читает файл с рецептами и возвращает словарь cook_book."""
    cook_book = {}
    with open(file_name, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f.readlines()]

    i = 0
    while i < len(lines):
        if lines[i] == '':
            i += 1
            continue

        dish_name = lines[i]
        i += 1

        if i >= len(lines):
            break

        try:
            ingredients_count = int(lines[i])
        except ValueError:
            # Если следующая строка не число, значит, что-то пошло не так — пропускаем
            i += 1
            continue
        i += 1

        ingredients = []
        for _ in range(ingredients_count):
            if i >= len(lines):
                break
            parts = [part.strip() for part in lines[i].split('|')]
            if len(parts) >= 3:
                ingredient = {
                    'ingredient_name': parts[0],
                    'quantity': int(parts[1]),
                    'measure': parts[2]
                }
                ingredients.append(ingredient)
            i += 1

        cook_book[dish_name] = ingredients

    return cook_book


def main():
    """Главная функция для демонстрации работы."""
    print("=" * 50)
    print("ЗАДАЧА №1: Чтение файла с рецептами")
    print("=" * 50)

    cook_book = read_cook_book('recipes.txt')

    print("\nПолученный словарь cook_book:")
    print(cook_book)

    print("\n" + "-" * 40)
    print("Красивый вывод:")
    print("-" * 40)
    for dish, ingredients in cook_book.items():
        print(f"\n{dish}:")
        for ing in ingredients:
            print(f" • {ing['ingredient_name']}: {ing['quantity']} {ing['measure']}")


if __name__ == "__main__":
    main()