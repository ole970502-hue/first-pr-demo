from wordcount import count_words


def test_counts_basic_words():
    result = count_words("the cat sat on the mat")
    assert result["the"] == 2
    assert result["cat"] == 1


def test_is_case_insensitive():
    result = count_words("Cat cat CAT")
    assert result["cat"] == 3


def test_empty_string_returns_empty_counter():
    result = count_words("")
    assert len(result) == 0
