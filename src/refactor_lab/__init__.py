"""
Refactor Lab: five modules intended for refactoring practice.

Exports a few primary entry points for convenience.
"""

from .lru_cache import LRUCache
from .text_normalize import normalize
from .stats import mean, variance, zscores
from .parsers import parse_query, build_query
from .iter_tools import chunked, windowed, pairwise

__all__ = [
    "LRUCache",
    "normalize",
    "mean",
    "variance",
    "zscores",
    "parse_query",
    "build_query",
    "chunked",
    "windowed",
    "pairwise",
]

