import math
import statistics as stats_stdlib
from typing import List

import pytest
from hypothesis import given, strategies as st

from refactor_lab.stats import mean, variance, zscores


nums = st.lists(st.floats(allow_nan=False, allow_infinity=False, width=32), min_size=1, max_size=200)


@given(nums)
def test_mean_matches_stdlib(xs: List[float]):
    assert math.isclose(mean(xs), stats_stdlib.mean(xs), rel_tol=1e-12, abs_tol=1e-12)


@given(nums)
def test_population_variance_matches_stdlib(xs: List[float]):
    assert math.isclose(variance(xs, sample=False), stats_stdlib.pvariance(xs), rel_tol=1e-10, abs_tol=1e-12)


@given(st.lists(st.floats(allow_nan=False, allow_infinity=False, width=32), min_size=2, max_size=200))
def test_sample_variance_matches_stdlib(xs: List[float]):
    assert math.isclose(variance(xs, sample=True), stats_stdlib.variance(xs), rel_tol=1e-10, abs_tol=1e-12)


@given(nums)
def test_zscores_properties(xs: List[float]):
    zs = zscores(xs)
    assert len(zs) == len(xs)
    if len(set(xs)) == 1:
        assert all(z == 0.0 for z in zs)
    else:
        # Mean ~ 0 and stdev ~ 1
        m = stats_stdlib.mean(zs)
        sd = stats_stdlib.pstdev(zs)
        assert math.isfinite(m) and math.isfinite(sd)
        assert abs(m) < 1e-9
        assert math.isclose(sd, 1.0, rel_tol=1e-9, abs_tol=1e-9)

