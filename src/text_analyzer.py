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
