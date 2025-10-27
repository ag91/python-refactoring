from __future__ import annotations

import re
import unicodedata
from typing import Final

_SEPS: Final[re.Pattern[str]] = re.compile(r"[^A-Za-z0-9]+")
_DASHES: Final[re.Pattern[str]] = re.compile(r"-{2,}")


def normalize(text: str, *, lower: bool = True, ascii_only: bool = True, sep: str = "-") -> str:
    """
    Convert text into a normalized, URL-friendly slug.
    - Collapses runs of non-alphanumerics into a single separator
    - Optionally lowercases
    - Optionally strips accents to ASCII
    - Trims leading/trailing separators

    Refactoring guidance (preserve current defaults/outputs):
    - Consolidate separator logic: remove special-casing of "_" when sep != "_";
      use one consistent collapsing path for any custom separator.
    - Unicode handling: Document or parameterize normalization strategy (NFKD),
      consider exposing toggles for transliteration vs. ASCII drop.
    - Performance/readability: Precompile patterns or refactor sequence of replaces
      into clearer, single-purpose steps with comments/examples.
    """
    # Convert to string early (support objects with __str__)
    s = "" if text is None else str(text)
    if ascii_only:
        # NFKD decomposition + ASCII encoding to drop diacritics
        s = unicodedata.normalize("NFKD", s)
        # Ignore undecodable chars rather than raising
        s = s.encode("ascii", "ignore").decode("ascii")
    if lower:
        s = s.lower()
    # Replace any group of non-alnum with separator
    s = _SEPS.sub(sep, s)
    # Collapse multiple separators into one
    if sep:
        s = s.replace("_", sep) if sep != "_" else s  # a little arbitrary, invites refactor
        if sep == "-":
            s = _DASHES.sub("-", s)
        else:
            # Generic collapse for arbitrary sep
            repeated = re.compile(re.escape(sep) + r"{2,}")
            s = repeated.sub(sep, s)
    # Trim separators from ends
    if sep and s:
        while s.startswith(sep):
            s = s[len(sep) :]
        while s.endswith(sep):
            s = s[: -len(sep)]
    return s
