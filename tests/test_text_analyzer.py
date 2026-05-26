from src.text_analyzer import (
    count_letter_frequency,
    count_words,
    normalize_text,
)


def run_isolated_checks() -> None:
    # Набор разных входных фрагментов для изолированной проверки.
    cases = [
        {
            "text": "Привет,   мир! Привет...",
            "expected_words": 3,
            "expected_frequency": {"п": 2, "р": 3, "и": 3, "в": 2, "е": 2, "т": 2, "м": 1},
        },
        {
            "text": "  Aaa bb, c!  ",
            "expected_words": 3,
            "expected_frequency": {"a": 3, "b": 2, "c": 1},
        },
        {
            "text": "123 !!!",
            "expected_words": 2,
            "expected_frequency": {},
        },
    ]

    # Проверяем каждый кейс независимо, чтобы быстро находить ошибки.
    for index, case in enumerate(cases, start=1):
        normalized = normalize_text(case["text"])
        words_total = count_words(normalized)
        frequency = count_letter_frequency(normalized)

        assert words_total == case["expected_words"], (
            f"Case {index}: ожидалось {case['expected_words']} слов, получено {words_total}"
        )
        assert frequency == case["expected_frequency"], (
            f"Case {index}: ожидалась частота {case['expected_frequency']}, получено {frequency}"
        )

    print("Изолированные проверки пройдены успешно.")


if __name__ == "__main__":
    # Позволяет запустить файл отдельно: python tests/test_text_analyzer.py
    run_isolated_checks()
