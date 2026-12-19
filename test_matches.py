"""Calendar alignment contracts for the API and Python package."""
import unittest

import pandas as pd
from fastapi.testclient import TestClient

from api import app
from river_atlas import compare_months, station_matches


class MatchTests(unittest.TestCase):
    def setUp(self):
        self.frame = pd.DataFrame([
            (1, '2020-01-01', 0), (2, '2020-01-01', 2),
            (1, '2020-01-02', 6), (2, '2020-01-02', 2),
            (1, '2020-02-29', 9), (2, '2020-02-29', 2),
            (1, '2021-02-01', 7), (2, '2021-02-02', 1),
            (3, '2020-01-01', None), (3, '2020-01-07', 3),
            (4, '2019-02-05', 8),
        ], columns=['id', 'date', 'O2'])
        self.frame.date = pd.to_datetime(self.frame.date)

    def test_calendar_counts(self):
        r = station_matches(self.frame, 1, 'O2')
        self.assertEqual([x['station'] for x in r], [2, 3, 4])
        self.assertEqual([x['shared_months'] for x in r], [3, 1, 0])
        self.assertEqual([x['shared_dates'] for x in r], [3, 0, 0])
        self.assertEqual(r[0]['months_with_shared_dates'], 2)
        self.assertEqual(station_matches(self.frame, 1, 'O2', 2021, 2021)[0]['shared_dates'], 0)

    def test_equal_month_weight_after_filtering(self):
        r = compare_months(self.frame, 1, 2, 'O2', same_dates=True)
        self.assertEqual(r['readings'], [3, 3])
        self.assertEqual(r['mean_difference'], 4)
        self.assertEqual(compare_months(self.frame, 2, 1, 'O2', same_dates=True)['mean_difference'], -4)
        with self.assertRaisesRegex(ValueError, "No shared dates"):
            compare_months(self.frame, 1, 3, 'O2', same_dates=True)

    def test_reference(self):
        client = TestClient(app)
        rows = client.get('/stations/14/matches?indicator=O2&rank=dates').json()
        self.assertEqual(len(rows), 21)
        self.assertEqual(rows[0]['station'], 15)
        self.assertEqual(next(r for r in rows if r['station'] == 13),
                         dict(station=13, shared_months=147, shared_dates=141,
                              months_with_shared_dates=139))
        result = client.get('/stations/14/compare/13?indicator=O2&same_dates=true').json()
        self.assertEqual(result['shared_months'], 139)
        self.assertAlmostEqual(result['mean_difference'], .096367, places=6)

    def test_bad_requests(self):
        client = TestClient(app)
        for path, status in [('99/matches?indicator=O2', 404),
                             ('14/matches?indicator=O2&rank=other', 422),
                             ('14/matches?indicator=O2&start=2010&end=2009', 422),
                             ('1/compare/5?indicator=O2&same_dates=true', 404)]:
            self.assertEqual(client.get('/stations/'+path).status_code, status)
