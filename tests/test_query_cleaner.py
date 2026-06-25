def test_clean_query_strip_and_limit():
    from search_r1_improved.search.query_cleaner import clean_query

    q = "   Alan Turing biography   "
    cleaned = clean_query(q, max_chars=64)

    assert cleaned.text == "Alan Turing biography"
    assert cleaned.is_empty is False
    assert cleaned.is_valid is True


def test_empty_query_invalid():
    from search_r1_improved.search.query_cleaner import clean_query

    cleaned = clean_query("   ")
    assert cleaned.is_empty is True
    assert cleaned.is_valid is False


def test_clean_query_truncates_to_max_chars():
    from search_r1_improved.search.query_cleaner import clean_query

    cleaned = clean_query("abcdef", max_chars=3)
    assert cleaned.text == "abc"
    assert cleaned.was_truncated is True
