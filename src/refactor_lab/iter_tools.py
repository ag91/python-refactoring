from __future__ import annotations

from typing import Generator, Iterable, Iterator, List, Sequence, Tuple, TypeVar

T = TypeVar("T")


def chunked(iterable: Iterable[T], n: int) -> Iterator[List[T]]:
    """
    Yield lists of size n (last may be shorter).
    Simple but not maximally efficient (can be refactored to itertools-based).

    Refactoring guidance:
    - Consider using iter + islice approach for clearer batching without buffers.
    - Decide whether to yield tuples for immutability or keep lists for mutability.
    """
    if n <= 0:
        raise ValueError("chunk size must be > 0")
    buf: List[T] = []
    for x in iterable:
        buf.append(x)
        if len(buf) >= n:
            yield buf
            buf = []
    if buf:
        yield buf


def windowed(iterable: Iterable[T], n: int, *, step: int = 1) -> Iterator[Tuple[T, ...]]:
    """
    Sliding windows over an iterable.
    - step controls how far the window advances after each yield.
    - For n <= 0 or step <= 0, raises ValueError.

    Refactoring guidance:
    - Use deque or itertools (tee/islice) for efficiency and clarity.
    - Clearly document behavior when the input is shorter than n and when step > 1.
    """
    if n <= 0:
        raise ValueError("window size must be > 0")
    if step <= 0:
        raise ValueError("step must be > 0")
    buf: List[T] = []
    it = iter(iterable)
    # seed buffer
    try:
        for _ in range(n):
            buf.append(next(it))
    except StopIteration:
        return
    yield tuple(buf)
    # advance
    for x in it:
        buf.append(x)
        # drop to size n while stepping
        for _ in range(step):
            if not buf:
                break
            buf.pop(0)
        if len(buf) == n:
            yield tuple(buf)
        elif len(buf) < n:
            # Need to refill buf to length n; try to pull from iterator
            while len(buf) < n:
                try:
                    buf.append(next(it))
                except StopIteration:
                    return
            yield tuple(buf)


def pairwise(iterable: Iterable[T]) -> Iterator[Tuple[T, T]]:
    """
    Yield consecutive overlapping pairs: (s0, s1), (s1, s2), ...

    Refactoring guidance:
    - Implement via itertools.pairwise (Python 3.10+: backport pattern with tee).
    - Decide on return container (tuple) and maintain order guarantees.
    """
    it = iter(iterable)
    try:
        prev = next(it)
    except StopIteration:
        return
    for x in it:
        yield (prev, x)
        prev = x
