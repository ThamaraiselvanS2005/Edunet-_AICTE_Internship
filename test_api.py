import unittest
from fastapi.testclient import TestClient
from api import app


class ApiTest(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_stations(self):
        stations = self.client.get('/stations').json()
        self.assertEqual(len(stations), 22)
        self.assertEqual(sum(s['samples'] for s in stations), 2861)

    def test_series(self):
        data = self.client.get('/stations/14/summary?indicator=O2').json()
        self.assertEqual(data['valid'], 259)
        self.assertAlmostEqual(data['mean'],8.9123,places=4)

    def test_rejections(self):
        for query, status in [('14/summary?indicator=X',422),
                              ('99/summary?indicator=CL',404),
                              ('1/summary?indicator=CL&start=2021&end=2000',422)]:
            self.assertEqual(self.client.get('/stations/'+query).status_code,status)

    def test_monthly_comparison(self):
        d = self.client.get('/stations/14/compare/13?indicator=O2').json()
        self.assertEqual(d['shared_months'],147)
        self.assertEqual(d['readings'],[150,149])
        self.assertEqual(d['largest_absolute_gap_month'],'2009-12')
        self.assertAlmostEqual(d['median_difference'],.3)
        self.assertAlmostEqual(d['mean_difference'],.079082,places=6)
        self.assertAlmostEqual(d['difference_that_month'],-53.4)
        self.assertAlmostEqual(d['mean_without_that_month'],.445377,places=5)

    def test_no_overlap(self):
        for a,b,status in [(1,5,404),(1,1,422),(14,99,404)]:
            r = self.client.get(f'/stations/{a}/compare/{b}?indicator=O2')
            self.assertEqual(r.status_code,status)
