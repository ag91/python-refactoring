from __future__ import annotations

import collections
from typing import Dict, Generic, Iterable, Iterator, List, MutableMapping, Tuple, TypeVar

K = TypeVar("K")
V = TypeVar("V")


class LRUCache(Generic[K, V]):
    """
    A simple LRU cache with fixed capacity.

    Refactoring guidance (keep tests passing):
    - Complexity: _order is a list; touching or evicting can be O(n). Replace with
      a better structure (e.g., collections.OrderedDict or a custom DLL) to get O(1)
      access/move/evict while preserving public behavior.
    - API polish: Consider supporting Mapping-like dunder methods (__getitem__,
      __setitem__, __contains__) and maybe __iter__/items order guarantees.
    - State clarity: Reduce defensive try/except blocks by making data structure
      invariants explicit and centralizing eviction logic.
    - Repr and debug: Make __repr__ efficient and unambiguous for large caches.
    """

    def __init__(self, capacity: int = 128) -> None:
        if not isinstance(capacity, int) or capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self._cap: int = capacity
        self._order: collections.OrderedDict = collections.OrderedDict()  # least-recently used at index 0, most-recently used at end

    def __len__(self) -> int:
        return len(self._order)

    def __contains__(self, key: K) -> bool:
        return self._order.get(key) is not None

    def __iter__(self) -> Iterator[K]:
        # iterate from most-recently used to least-recently used
        for k in reversed(self._order.keys()):
            yield k

    def __getitem__(self, key: K) -> V | None:
        return self.get(key)

    def get(self, key: K, default: V | None = None) -> V | None:
        v = self._order.get(key)
        if v:
            self._order.move_to_end(key, last=False)
        return v

    def __setitem__(self, key: K, value: V) -> None:
        return self.set(key,value)

    def set(self, key: K, value: V) -> None:
        if self._order.get(key):
            self._order[key] = value
            self._order.move_to_end(key, last=False)
            return
        self._order[key] = value
        self._order.move_to_end(key, last=False)
        if len(self._order) > self._cap:
            self._order.popitem()

    def items(self) -> Iterable[Tuple[K, V]]:
        # Return items from most to least recent
        return iter(self._order.items())

    # Convenience aliases
    def put(self, key: K, value: V) -> None:
        self.set(key, value)

    def __repr__(self) -> str:
        body = self._order
        return f"LRUCache({{{body.__repr__().removeprefix('OrderedDict(')[:-1]}}}, capacity={self._cap})"
