from __future__ import annotations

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
        self._data: Dict[K, V] = {}
        self._order: List[K] = []  # least-recently used at index 0, most-recently used at end

    def __len__(self) -> int:
        return len(self._data)

    def __contains__(self, key: K) -> bool:
        return key in self._data

    def __iter__(self) -> Iterator[K]:
        # iterate from most-recently used to least-recently used
        for k in reversed(self._order):
            yield k

    def _touch(self, key: K) -> None:
        # move key to the end (most recently used)
        try:
            idx = self._order.index(key)
        except ValueError:
            return
        else:
            # remove and append; O(n) but simple
            del self._order[idx]
            self._order.append(key)

    def get(self, key: K, default: V | None = None) -> V | None:
        if key in self._data:
            self._touch(key)
            return self._data[key]
        return default

    def set(self, key: K, value: V) -> None:
        if key in self._data:
            self._data[key] = value
            self._touch(key)
            return
        self._data[key] = value
        self._order.append(key)
        if len(self._data) > self._cap:
            # Evict least-recently used
            try:
                lru = self._order.pop(0)
            except IndexError:
                # Should not happen, but keep defensive
                lru = None  # type: ignore[assignment]
            if lru is not None:
                try:
                    del self._data[lru]
                except KeyError:
                    # Inconsistent state; safe-guard cleanup
                    pass

    def items(self) -> Iterable[Tuple[K, V]]:
        # Return items from most to least recent
        for k in self:
            yield (k, self._data[k])

    # Convenience aliases
    def put(self, key: K, value: V) -> None:
        self.set(key, value)

    def __repr__(self) -> str:
        body = ", ".join(f"{k!r}: {self._data[k]!r}" for k in self._order)
        return f"LRUCache({{{body}}}, capacity={self._cap})"
