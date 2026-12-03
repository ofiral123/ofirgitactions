from app import count_words, count_characters, count_unique_words


def test_count_words():
    assert count_words("Hello World") == 2


def test_count_characters():
    assert count_characters("Hello") == 5
    assert count_characters("") == 0


def test_count_unique_words():
    assert count_unique_words("Hello World Hello") == 2


def test_empty_text():
    assert count_words("") == 0
    assert count_characters("") == 0
    assert count_unique_words("") == 0


def test_multiple_spaces():
    assert count_words("Hello    World") == 2


def test_uppercase():
    assert count_unique_words("Hello hello HELLO") == 1