def get_text_input() -> str:
    # Получаем текст от пользователя через стандартный ввод.
    return input("Введите текст для анализа: ")


def normalize_text(text: str) -> str:
    # split() без аргументов убирает повторные пробелы и пробелы по краям.
    # join() собирает слова обратно через один пробел.
    return " ".join(text.split())


def count_words(text: str) -> int:
    # Если после очистки строка пустая, слов нет.
    if not text:
        return 0
    # В нормализованной строке слова разделены одним пробелом.
    return len(text.split(" "))


def count_letter_frequency(text: str) -> dict[str, int]:
    # Словарь для накопления количества каждой буквы.
    frequency: dict[str, int] = {}

    # Перебираем исходный текст посимвольно.
    for char in text.lower():
        # Учитываем только буквы, игнорируя цифры, знаки и пробелы.
        if not char.isalpha():
            continue

        # Увеличиваем счетчик буквы или добавляем ее в словарь.
        frequency[char] = frequency.get(char, 0) + 1

    return frequency


def format_frequency_report(frequency: dict[str, int]) -> list[str]:
    # Для стабильного и удобного вывода сортируем по частоте и букве.
    sorted_items = sorted(frequency.items(), key=lambda item: (-item[1], item[0]))

    # Формируем строки отчета, которые затем удобно печатать в main.
    return [f"'{letter}': {count}" for letter, count in sorted_items]
