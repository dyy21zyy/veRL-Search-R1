def test_format_search_results():
    from search_r1_improved.rollout.result_formatter import format_search_results

    results = [
        {"title": "Alan Turing", "text": "Alan Turing was a mathematician.", "score": 0.9}
    ]

    text = format_search_results(results, max_chars_per_result=200)

    assert "[Search Results]" in text
    assert "1. Alan Turing" in text
    assert "mathematician" in text


def test_format_multiple_search_results_with_blank_line():
    from search_r1_improved.rollout.result_formatter import format_search_results

    results = [
        {"title": "First", "text": "First text"},
        {"title": "Second", "text": "Second text"},
    ]

    text = format_search_results(results)

    assert "1. First\n   First text" in text
    assert "\n\n2. Second\n   Second text" in text


def test_format_search_results_truncates_text():
    from search_r1_improved.rollout.result_formatter import format_search_results

    text = format_search_results([{"title": "T", "text": "abcdef"}], max_chars_per_result=3)

    assert "abc" in text
    assert "abcdef" not in text
