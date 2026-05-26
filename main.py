from src.text_analyzer import (
    count_letter_frequency,
    count_word_frequency,
    count_words,
    format_frequency_report,
    get_most_frequent_words,
    get_text_input,
    normalize_text,
)


def main() -> None:
    # Читаем исходную строку из консоли.
    raw_text = get_text_input()

    # Убираем лишние пробелы: по краям и между словами.
    cleaned_text = normalize_text(raw_text)

    # Считаем количество слов в очищенном тексте.
    words_total = count_words(cleaned_text)

    # Выполняем частотный анализ букв и слов.
    letter_frequency = count_letter_frequency(cleaned_text)
    word_frequency = count_word_frequency(cleaned_text)

    # Определяем наиболее часто встречающиеся слова.
    top_words = get_most_frequent_words(word_frequency)

    # Выводим основную информацию анализа.
    print("\n" + "=" * 44)
    print("ИТОГОВАЯ СТАТИСТИКА ТЕКСТА")
    print("=" * 44)

    # Для пустой строки показываем понятное сообщение и нулевые показатели.
    if not cleaned_text:
        print("Введена пустая строка.")
    else:
        print(f"Нормализованный текст: {cleaned_text}")

    print(f"Количество слов: {words_total}")

    # Выводим статистику по буквам.
    print("\n" + "-" * 44)
    for line in format_frequency_report(letter_frequency, "Частота букв:"):
        print(line)

    # Выводим статистику по словам.
    print("\n" + "-" * 44)
    for line in format_frequency_report(word_frequency, "Частота слов:"):
        print(line)

    # Выводим слова-лидеры по частоте.
    print("\n" + "-" * 44)
    print("Наиболее употребляемые слова:")
    if not top_words:
        print("Нет данных.")
    else:
        for word, count in top_words:
            print(f"{word}: {count}")


if __name__ == "__main__":
    # Запускаем программу только при прямом запуске файла.
    main()
