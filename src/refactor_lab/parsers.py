from __future__ import annotations

from typing import Dict, Iterable, Tuple
from urllib.parse import quote_plus, unquote_plus


def parse_query(qs: str, *, keep_blank_values: bool = True) -> Dict[str, str]:
    """
    Parse a query string into a dict of last-occurrence key/value pairs.
    - Decodes percent-encoding and '+' as space.
    - Keeps only the last value for repeated keys (invites refactor to multi-dict).
    - Optionally drops keys whose value is empty if keep_blank_values=False.

    Refactoring guidance:
    - Adopt urllib.parse.parse_qsl/parse_qs to handle edge cases robustly.
    - Decide and document whether duplicates should be preserved (list of pairs
      or multi-dict) and adjust tests accordingly if you change the contract.
    - Validate inputs and handle malformed segments predictably (e.g., trailing &).
    """
    if qs.startswith("?"):
        qs = qs[1:]
    result: Dict[str, str] = {}
    if not qs:
        return result
    # A very manual approach; stdlib has better options (parse_qs/parse_qsl).
    for chunk in qs.split("&"):
        if not chunk:
            continue
        if "=" in chunk:
            k, v = chunk.split("=", 1)
        else:
            k, v = chunk, ""
        key = unquote_plus(k)
        val = unquote_plus(v)
        if val == "" and not keep_blank_values:
            # Skip empty values entirely
            continue
        result[key] = val
    return result


def build_query(items: Dict[str, str] | Iterable[Tuple[str, str]]) -> str:
    """
    Build a query string from a dict or iterable of (key, value) pairs.
    Uses quote_plus for compatibility with parse_query.

    Refactoring guidance:
    - Provide stable ordering or accept an ordered input to ensure deterministic
      serialization for testing/reproducibility.
    - Consider optional safe characters, encoding strategies, or a richer API.
    """
    if isinstance(items, dict):
        pairs = list(items.items())
    else:
        pairs = list(items)
    out = []
    for k, v in pairs:
        out.append(f"{quote_plus(str(k))}={quote_plus(str(v))}")
    return "&".join(out)
