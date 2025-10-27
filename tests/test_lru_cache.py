import collections
from typing import Any, Dict, List, Tuple

import pytest
from hypothesis import given, strategies as st

from refactor_lab.lru_cache import LRUCache


class ModelLRU:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.od = collections.OrderedDict()

    def set(self, k: Any, v: Any) -> None:
        if k in self.od:
            self.od.move_to_end(k)
        self.od[k] = v
        if len(self.od) > self.cap:
            self.od.popitem(last=False)

    def get(self, k: Any, default=None):
        if k in self.od:
            v = self.od[k]
            self.od.move_to_end(k)
            return v
        return default

    def items_mru(self):
        # yield most-recently used first
        return list(reversed(list(self.od.items())))


@given(
    capacity=st.integers(min_value=1, max_value=10),
    ops=st.lists(
        st.one_of(
            st.tuples(st.just("set"), st.integers(-5, 5), st.integers(-100, 100)),
            st.tuples(st.just("get"), st.integers(-5, 5), st.none()),
        ),
        min_size=0,
        max_size=200,
    ),
)
def test_lru_behavior_matches_model(capacity: int, ops: List[Tuple[str, int, Any]]):
    ref = ModelLRU(capacity)
    sut = LRUCache(capacity)
    for op, key, val in ops:
        if op == "set":
            ref.set(key, val)
            sut.set(key, val)
        else:
            r1 = ref.get(key, None)
            r2 = sut.get(key, None)
            assert r1 == r2
    # Compare ordered items (MRU first)
    assert list(sut.items()) == ref.items_mru()


def test_eviction_order_simple():
    c = LRUCache(2)
    c.set("a", 1)
    c.set("b", 2)
    # Access "a" to make it MRU
    assert c.get("a") == 1
    # Insert "c" should evict "b"
    c.set("c", 3)
    assert "b" not in c and "a" in c and "c" in c

