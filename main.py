from src.text_analyzer import (
    count_letter_frequency,
    count_words,
    format_frequency_report,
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

    # Выполняем частотный анализ только по буквам.
    letter_frequency = count_letter_frequency(cleaned_text)

    # Преобразуем словарь в готовые строки для аккуратного вывода.
    frequency_lines = format_frequency_report(letter_frequency)

    # Выводим основную информацию анализа.
    print("\n=== Результаты анализа текста ===")
    print(f"Нормализованный текст: {cleaned_text}")
    print(f"Количество слов: {words_total}")

    # Выводим статистику по буквам отдельным блоком.
    print("\nЧастотный анализ букв:")
    if not frequency_lines:
        # Если букв в тексте нет, явно сообщаем об этом пользователю.
        print("Буквы не найдены.")
    else:
        for line in frequency_lines:
            print(line)


if __name__ == "__main__":
    # Запускаем программу только при прямом запуске файла.
    main()
