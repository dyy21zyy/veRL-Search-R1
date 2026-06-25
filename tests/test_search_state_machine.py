def test_no_search_text_stays_gen():
    from search_r1_improved.rollout.search_state_machine import SearchStateMachine
    from search_r1_improved.utils.constants import STATE_GEN

    sm = SearchStateMachine(max_turns=2)
    result = sm.update(sample_id=0, decoded_text="Reasoning without search")

    assert result.state == STATE_GEN
    assert result.query_content is None
    assert result.is_valid_search is False
    assert result.should_call_search is False
    assert result.search_count == 0


def test_extract_single_search_query():
    from search_r1_improved.rollout.search_state_machine import SearchStateMachine

    sm = SearchStateMachine(max_turns=2)
    text = "Reasoning... <search>Alan Turing biography</search> continue"
    result = sm.update(sample_id=0, decoded_text=text)

    assert result.query_content == "Alan Turing biography"
    assert result.is_valid_search is True
    assert result.redundant_flag is False
    assert result.search_count == 1
    assert result.should_call_search is True


def test_waits_for_search_end():
    from search_r1_improved.rollout.search_state_machine import SearchStateMachine
    from search_r1_improved.utils.constants import STATE_WAIT_SEARCH_END

    sm = SearchStateMachine(max_turns=2)
    result = sm.update(sample_id=0, decoded_text="Reasoning <search>Alan Turing")

    assert result.state == STATE_WAIT_SEARCH_END
    assert result.query_content is None
    assert result.is_valid_search is False
    assert result.should_call_search is False


def test_redundant_query_is_flagged():
    from search_r1_improved.rollout.search_state_machine import SearchStateMachine

    sm = SearchStateMachine(max_turns=3)

    first = sm.update(0, "aaa <search>Alan Turing</search>")
    second = sm.update(0, "bbb <search>Alan Turing</search>")

    assert first.is_valid_search is True
    assert second.redundant_flag is True
    assert second.is_valid_search is False
    assert second.should_call_search is False


def test_exceeding_max_turns_is_invalid():
    from search_r1_improved.rollout.search_state_machine import SearchStateMachine

    sm = SearchStateMachine(max_turns=1)
    first = sm.update(0, "aaa <search>Alan Turing</search>")
    second = sm.update(0, "bbb <search>Ada Lovelace</search>")

    assert first.is_valid_search is True
    assert second.is_valid_search is False
    assert second.should_call_search is False
    assert second.search_count == 1


def test_empty_query_is_invalid():
    from search_r1_improved.rollout.search_state_machine import SearchStateMachine

    sm = SearchStateMachine(max_turns=2)
    result = sm.update(0, "aaa <search>   </search>")

    assert result.query_content == ""
    assert result.is_valid_search is False
    assert result.should_call_search is False
