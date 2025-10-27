import re
import string

from hypothesis import given, strategies as st

from refactor_lab.text_normalize import normalize

allowed = re.compile(r"^[a-z0-9-]*$")


@given(st.text())
def test_idempotent_default(s: str):
    n1 = normalize(s)
    n2 = normalize(n1)
    assert n1 == n2


@given(st.text())
def test_default_charset(s: str):
    n = normalize(s)
    assert allowed.match(n) is not None


@given(st.text(alphabet=st.sampled_from(list(string.ascii_letters + string.digits))))
def test_alphanumerics_preserved_lowercased(s: str):
    # Letters and digits only -> output is same letters/digits lowercased
    # Use ascii_only=False so non-ASCII letters are preserved
    n = normalize(s, ascii_only=False)
    assert n == s.lower()
