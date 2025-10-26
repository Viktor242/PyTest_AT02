import pytest
from main import count_vowels


def test_only_vowels():
    """Строка содержит только гласные"""
    assert count_vowels("аеёиоуыэюяАЕЁИОУЫЭЮЯ") == 20


def test_no_vowels():
    """Строка не содержит гласных"""
    assert count_vowels("йцкнгшщзхфвпрлдтсчм") == 0


def test_mixed_case():
    """Смешанные буквы, включая прописные и строчные"""
    assert count_vowels("Привет!") == 2


@pytest.mark.parametrize("text, expected", [
    ("АЕ", 2),
    ("мир", 1),
    ("тЕст", 1),
    ("", 0),
])
def test_count_vowels_param(text, expected):
    assert count_vowels(text) == expected