from src.text_analyzer import count_words, get_text_input, normalize_text


def main() -> None:
    # Читаем исходную строку из консоли.
    raw_text = get_text_input()
    # Убираем лишние пробелы: по краям и между словами.
    cleaned_text = normalize_text(raw_text)
    # Считаем количество слов в очищенном тексте.
    words_total = count_words(cleaned_text)

    # Выводим результат анализа пользователю.
    print(f"Нормализованный текст: {cleaned_text}")
    print(f"Количество слов: {words_total}")


if __name__ == "__main__":
    # Запускаем программу только при прямом запуске файла.
    main()
