from app import count_characters, count_unique_words, count_words, most_common_word


def test_count_words():
    assert count_words("Hello World") == 2


def test_count_characters():
    assert count_characters("Hello") == 5


def test_count_unique_words():
    assert count_unique_words("Hello World Hello") == 2


def test_empty_text():
    assert count_words("") == 0
    assert count_characters("") == 0
    assert count_unique_words("") == 0
    assert most_common_word("") is None


def test_multiple_spaces():
    assert count_words("Hello    World") == 2


def test_uppercase():
    assert count_unique_words("Hello hello HELLO") == 1


def test_most_common_word():
    assert most_common_word("Hello World hello world") == 'hello'
    assert most_common_word("Hello World") == 'hello'
    assert most_common_word("Hello World hello hello") == 'hello'