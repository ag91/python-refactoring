from typing import List

from hypothesis import given, strategies as st

from refactor_lab.iter_tools import chunked, pairwise, windowed


@given(st.lists(st.integers(), max_size=200), st.integers(min_value=1, max_value=20))
def test_chunked_roundtrip(xs: List[int], n: int):
    back = [y for chunk in chunked(xs, n) for y in chunk]
    assert back == xs
    # All chunk sizes are <= n and last one may be shorter
    for chunk in chunked(xs, n):
        assert 0 < len(chunk) <= n


@given(st.lists(st.integers(), min_size=0, max_size=50), st.integers(min_value=1, max_value=10))
def test_windowed_basic(xs: List[int], n: int):
    wins = list(windowed(xs, n))
    expected_len = max(len(xs) - n + 1, 0)
    assert len(wins) == expected_len
    # Check contents match sliding slices
    for i in range(expected_len):
        assert list(wins[i]) == xs[i : i + n]


@given(st.lists(st.integers(), min_size=0, max_size=100))
def test_pairwise_matches_slicing(xs: List[int]):
    pairs = list(pairwise(xs))
    expected = list(zip(xs, xs[1:]))
    assert pairs == expected

