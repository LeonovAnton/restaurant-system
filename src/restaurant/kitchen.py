"""Черга кухні."""

# Скільки хвилин страва може готуватися без позначки «Затримка» (ФВ-3.4)
DELAY_LIMIT_MIN = 15


def is_delayed(minutes: int) -> bool:
    """Повертає True, якщо страва готується довше за норму."""
    return minutes > DELAY_LIMIT_MIN
