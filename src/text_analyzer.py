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


def _extract_words(text: str) -> list[str]:
    # Небуквенно-цифровые символы заменяем пробелом, чтобы убрать пунктуацию.
    cleaned_chars = [char.lower() if char.isalnum() else " " for char in text]

    # Разбиваем по пробелам и убираем пустые элементы.
    return "".join(cleaned_chars).split()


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


def count_word_frequency(text: str) -> dict[str, int]:
    # Получаем слова без пунктуации в нижнем регистре.
    words = _extract_words(text)

    # Считаем частоту каждого слова.
    frequency: dict[str, int] = {}
    for word in words:
        frequency[word] = frequency.get(word, 0) + 1

    return frequency


def get_most_frequent_words(word_frequency: dict[str, int]) -> list[tuple[str, int]]:
    # Для пустого словаря сразу возвращаем пустой результат.
    if not word_frequency:
        return []

    # Находим максимальную частоту встречаемости слова.
    top_count = max(word_frequency.values())

    # Возвращаем все слова-лидеры, отсортированные по алфавиту.
    leaders = [
        (word, count) for word, count in word_frequency.items() if count == top_count
    ]
    return sorted(leaders, key=lambda item: item[0])


def format_frequency_report(frequency: dict[str, int], title: str) -> list[str]:
    # Для стабильного и удобного вывода сортируем по частоте и ключу.
    sorted_items = sorted(frequency.items(), key=lambda item: (-item[1], item[0]))

    # Формируем компактный отчет с заголовком.
    lines = [title]
    if not sorted_items:
        lines.append("Нет данных.")
        return lines

    for item, count in sorted_items:
        lines.append(f"{item}: {count}")

    return lines
