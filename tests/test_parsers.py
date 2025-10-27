from typing import Dict

from hypothesis import given, strategies as st

from refactor_lab.parsers import build_query, parse_query


def dict_of_text():
    # Limit size to keep test runtime reasonable.
    # Avoid extremely long strings to keep CI snappy.
    text = st.text(max_size=20)
    return st.dictionaries(keys=text, values=text, max_size=20)


@given(dict_of_text())
def test_round_trip_through_build_and_parse(d: Dict[str, str]):
    qs = build_query(d)
    out = parse_query(qs)
    assert out == d


@given(dict_of_text())
def test_leading_question_mark_is_ok(d: Dict[str, str]):
    qs = "?" + build_query(d)
    out = parse_query(qs)
    assert out == d


@given(st.dictionaries(st.text(max_size=10), st.one_of(st.text(max_size=10), st.just("")), max_size=20))
def test_drop_blank_values_when_requested(d: Dict[str, str]):
    qs = build_query(d)
    out = parse_query(qs, keep_blank_values=False)
    assert all(v != "" for v in out.values())
    # Non-blank pairs remain
    for k, v in d.items():
        if v != "":
            assert out[k] == v

