import unittest

import numpy as np
import pandas as pd

from MyTT import CROSS


class CrossTests(unittest.TestCase):
    def test_series_compares_adjacent_observations_by_position(self):
        dates = pd.date_range("2026-01-01", periods=5)
        left = pd.Series([9, 11, 12, 10, 13], index=dates)
        right = pd.Series([10, 10, 10, 10, 10], index=dates)
        np.testing.assert_array_equal(CROSS(left, right), [False, True, False, False, True])

    def test_arrays_lists_and_scalar_threshold(self):
        expected = [False, True, False, False, True]
        left = [9, 11, 12, 10, 13]
        np.testing.assert_array_equal(CROSS(np.array(left), np.full(5, 10)), expected)
        np.testing.assert_array_equal(CROSS(left, [10] * 5), expected)
        np.testing.assert_array_equal(CROSS(np.array(left), 10), expected)

    def test_no_cross_until_second_observation(self):
        np.testing.assert_array_equal(CROSS([11], 10), [False])
        np.testing.assert_array_equal(CROSS([], 10), np.array([], dtype=bool))
