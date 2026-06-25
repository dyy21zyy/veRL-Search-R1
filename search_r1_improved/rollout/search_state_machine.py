"""Per-sample state machine for Search-R1 improved rollout search actions."""

from dataclasses import dataclass, field

from search_r1_improved.search.query_cleaner import clean_query
from search_r1_improved.utils.constants import (
    SEARCH_END,
    SEARCH_START,
    STATE_CALL_SEARCH,
    STATE_GEN,
    STATE_WAIT_SEARCH_END,
)


@dataclass
class SearchState:
    """Mutable search state tracked independently for each rollout sample."""

    state: str = STATE_GEN
    search_count: int = 0
    history_queries: list[str] = field(default_factory=list)
    last_processed_end: int = 0


@dataclass(frozen=True)
class SearchUpdate:
    """Outcome from feeding decoded text into the state machine."""

    state: str
    search_count: int
    query_content: str | None
    is_valid_search: bool
    redundant_flag: bool
    should_call_search: bool


class SearchStateMachine:
    """Detect complete ``<search>query</search>`` actions without mutating baseline code."""

    def __init__(self, max_turns: int = 2, max_query_chars: int = 256):
        self.max_turns = max_turns
        self.max_query_chars = max_query_chars
        self._states: dict[int, SearchState] = {}

    def _get_state(self, sample_id: int) -> SearchState:
        if sample_id not in self._states:
            self._states[sample_id] = SearchState()
        return self._states[sample_id]

    def update(self, sample_id: int, decoded_text: str) -> SearchUpdate:
        """Update one sample from decoded text and report whether search should run."""

        state = self._get_state(sample_id)
        search_start = decoded_text.find(SEARCH_START)
        if search_start < 0:
            state.state = STATE_GEN
            return SearchUpdate(state.state, state.search_count, None, False, False, False)

        query_start = search_start + len(SEARCH_START)
        search_end = decoded_text.find(SEARCH_END, query_start)
        if search_end < 0:
            state.state = STATE_WAIT_SEARCH_END
            return SearchUpdate(state.state, state.search_count, None, False, False, False)

        raw_query = decoded_text[query_start:search_end]
        cleaned = clean_query(raw_query, max_chars=self.max_query_chars)
        state.last_processed_end = search_end + len(SEARCH_END)

        query = cleaned.text
        redundant = query in state.history_queries if query else False
        under_turn_limit = state.search_count < self.max_turns
        is_valid = cleaned.is_valid and not redundant and under_turn_limit

        if is_valid:
            state.search_count += 1
            state.history_queries.append(query)
            state.state = STATE_CALL_SEARCH
            return SearchUpdate(state.state, state.search_count, query, True, False, True)

        state.state = STATE_GEN
        return SearchUpdate(state.state, state.search_count, query, False, redundant, False)
