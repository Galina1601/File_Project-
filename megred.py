import os


def count_lines_in_file(file_path):
    """
    Подсчитывает количество непустых строк в указанном файле.

    Аргументы:
        file_path (str): путь к файлу

    Возвращает:
        int: количество непустых строк
    """
    with open(file_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()

    # Оставляем только непустые строки (удаляем пустые)
    non_empty_lines = [line for line in lines if line.strip()]
    return len(non_empty_lines)


def merge_files_sorted(file_list, output_file):
    """
    Основная функция объединения файлов.

    Аргументы:
        file_list (list): список имён файлов для объединения
        output_file (str): имя выходного файла

    Возвращает:
        list: информация о файлах в порядке сортировки
    """
    files_info = []  # Здесь будем хранить данные о каждом файле

    # Проходим по всем переданным файлам
    for file_name in file_list:
        if os.path.exists(file_name):                      # Проверяем, существует ли файл
            line_count = count_lines_in_file(file_name)    # Считаем строки
            with open(file_name, 'r', encoding='utf-8') as f:
                content = f.read()                          # Читаем всё содержимое

            # Сохраняем информацию о файле
            files_info.append({
                'name': file_name,
                'lines': line_count,
                'content': content
            })
            print(f"  • {file_name}: {line_count} строк(и)")   # Выводим для отладки
        else:
            print(f"  ✗ {file_name} не найден, пропускаем")

    # Сортируем файлы по количеству строк (от меньшего к большему)
    files_info.sort(key=lambda x: x['lines'])

    # Записываем результат в итоговый файл
    with open(output_file, 'w', encoding='utf-8') as out_f:
        for idx, file_info in enumerate(files_info):
            # Служебная информация: имя файла и количество строк
            out_f.write(f"{file_info['name']}\n")
            out_f.write(f"{file_info['lines']}\n")
            # Содержимое файла
            out_f.write(file_info['content'])

            # Если это не последний файл, добавляем пустую строку между ними
            if idx != len(files_info) - 1:
                out_f.write('\n')

    return files_info


def main():
    """
    Главная функция: запускает объединение на тестовых файлах и выводит результат.
    """
    print("=" * 60)
    print("ЗАДАЧА №3: ОБЪЕДИНЕНИЕ ФАЙЛОВ С СОРТИРОВКОЙ ПО СТРОКАМ")
    print("=" * 60)

    # Список файлов, которые нужно объединить (можно изменить)
    files_to_merge = ['1.txt', '2.txt', '3.txt']

    print("\nЧитаю файлы и подсчитываю строки:")
    # Запускаем объединение
    result = merge_files_sorted(files_to_merge, 'merged.txt')

    print("\n" + "-" * 60)
    print("Порядок объединения (по возрастанию числа строк):")
    for i, file_info in enumerate(result, start=1):
        print(f"{i}. {file_info['name']} — {file_info['lines']} строк")

    print("\nИтоговый файл 'merged.txt' успешно создан!")
    print("\nСодержимое итогового файла:")
    print("-" * 60)
    # Выводим содержимое merged.txt для наглядности
    with open('merged.txt', 'r', encoding='utf-8') as f:
        print(f.read())


if __name__ == "__main__":
    main()