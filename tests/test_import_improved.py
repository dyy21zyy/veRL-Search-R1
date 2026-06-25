def test_import_search_r1_improved():
    import search_r1_improved


def test_import_constants():
    from search_r1_improved.utils.constants import (
        SEARCH_START,
        SEARCH_END,
        STATE_GEN,
        STATE_WAIT_SEARCH_END,
        STATE_CALL_SEARCH,
        STATE_INSERT_RESULT,
        STATE_FINISH,
    )

    assert SEARCH_START == "<search>"
    assert SEARCH_END == "</search>"
    assert STATE_GEN == "STATE_GEN"
