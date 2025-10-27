from __future__ import annotations

from math import fsum, sqrt
from typing import Iterable, List, Sequence


def mean(xs: Iterable[float]) -> float:
    """
    Compute the arithmetic mean.
    Intentionally uses fsum but collects to list first (room to refactor).

    Refactoring guidance:
    - Streaming: Avoid materializing full lists; compute online using fsum.
    - Typing/API: Consider supporting Decimals or Fractions via protocols, or make
      the float conversion explicit in one place.
    """
    data = list(xs)
    n = len(data)
    if n == 0:
        raise ValueError("mean of empty data")
    return fsum(float(x) for x in data) / n


def variance(xs: Iterable[float], *, sample: bool = False) -> float:
    """
    Compute variance (population by default, sample if sample=True).
    Naive two-pass approach (invites refactor to a stable algorithm).

    Refactoring guidance:
    - Use a numerically stable, one-pass algorithm (e.g., Welford).
    - Keep semantics the same for sample vs population and error cases.
    """
    data = list(float(x) for x in xs)
    n = len(data)
    if n == 0:
        raise ValueError("variance of empty data")
    if sample and n < 2:
        raise ValueError("sample variance requires at least two data points")
    m = mean(data)
    # Use fsum for better precision but still a naive algorithm
    var = fsum((x - m) * (x - m) for x in data)
    denom = (n - 1) if sample else n
    return var / denom


def zscores(xs: Iterable[float], *, sample: bool = False) -> List[float]:
    """
    Standardize data to zero-mean, unit-variance.
    When all inputs are equal, returns zeros instead of dividing by zero.

    Refactoring guidance:
    - Consider returning an iterator to reduce memory for large inputs.
    - Ensure consistent behavior when variance is zero or inputs are empty.
    """
    data = list(float(x) for x in xs)
    if not data:
        return []
    m = mean(data)
    var = variance(data, sample=sample)
    if var == 0.0:
        return [0.0 for _ in data]
    sd = sqrt(var)
    return [(x - m) / sd for x in data]
