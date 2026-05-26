from src.text_analyzer import (
    count_letter_frequency,
    count_word_frequency,
    count_words,
    get_most_frequent_words,
    normalize_text,
)


def run_isolated_checks() -> None:
    # Набор разных входных фрагментов для изолированной проверки.
    cases = [
        {
            "text": "Привет,   мир! Привет...",
            "expected_words": 3,
            "expected_letter_frequency": {
                "п": 2,
                "р": 3,
                "и": 3,
                "в": 2,
                "е": 2,
                "т": 2,
                "м": 1,
            },
            "expected_word_frequency": {"привет": 2, "мир": 1},
            "expected_top_words": [("привет", 2)],
        },
        {
            "text": "  Aaa bb, c!  ",
            "expected_words": 3,
            "expected_letter_frequency": {"a": 3, "b": 2, "c": 1},
            "expected_word_frequency": {"aaa": 1, "bb": 1, "c": 1},
            "expected_top_words": [("aaa", 1), ("bb", 1), ("c", 1)],
        },
        {
            "text": "123 !!!",
            "expected_words": 2,
            "expected_letter_frequency": {},
            "expected_word_frequency": {"123": 1},
            "expected_top_words": [("123", 1)],
        },
        {
            "text": "     ",
            "expected_words": 0,
            "expected_letter_frequency": {},
            "expected_word_frequency": {},
            "expected_top_words": [],
        },
    ]

    # Проверяем каждый кейс независимо, чтобы быстро находить ошибки.
    for index, case in enumerate(cases, start=1):
        normalized = normalize_text(case["text"])
        words_total = count_words(normalized)
        letter_frequency = count_letter_frequency(normalized)
        word_frequency = count_word_frequency(normalized)
        top_words = get_most_frequent_words(word_frequency)

        assert words_total == case["expected_words"], (
            f"Case {index}: ожидалось {case['expected_words']} слов, получено {words_total}"
        )
        assert letter_frequency == case["expected_letter_frequency"], (
            "Case "
            f"{index}: ожидалась частота букв {case['expected_letter_frequency']}, "
            f"получено {letter_frequency}"
        )
        assert word_frequency == case["expected_word_frequency"], (
            "Case "
            f"{index}: ожидалась частота слов {case['expected_word_frequency']}, "
            f"получено {word_frequency}"
        )
        assert top_words == case["expected_top_words"], (
            "Case "
            f"{index}: ожидались слова-лидеры {case['expected_top_words']}, "
            f"получено {top_words}"
        )

    print("Изолированные проверки пройдены успешно.")


if __name__ == "__main__":
    # Позволяет запустить файл отдельно: python tests/test_text_analyzer.py
    run_isolated_checks()
