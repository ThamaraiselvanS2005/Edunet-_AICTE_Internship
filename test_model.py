import unittest
from io import StringIO
import pandas as pd
from model import read_data, evaluate_year, TARGETS


class WaterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.frame = read_data()

    def test_snapshot(self):
        self.assertEqual((len(self.frame), self.frame.id.nunique()), (2861, 22))
        self.assertEqual(self.frame[TARGETS].isna().sum().tolist(), [3, 1, 3, 49, 28, 49])

    def test_invalid(self):
        for problem in ('duplicate', 'negative', 'bad_date'):
            data = self.frame.head(2).copy()
            if problem == 'duplicate':
                data.iloc[1] = data.iloc[0]
            elif problem == 'negative':
                data.loc[0, 'NO2'] = -1
            else:
                data.loc[0, 'date'] = pd.NaT
            with self.assertRaises(ValueError):
                read_data(StringIO(data.to_csv(sep=';', date_format='%d.%m.%Y', index=False)))

    def test_future_changes_cannot_affect_predictions(self):
        altered = self.frame.copy()
        altered.loc[altered.date.dt.year >= 2018, 'CL'] *= 2
        pd.testing.assert_frame_equal(evaluate_year(altered, 'CL', 2018),
                                      evaluate_year(self.frame, 'CL', 2018))

    def test_new_station(self):
        results = evaluate_year(self.frame, 'NO3', 2019)
        self.assertNotIn(5, self.frame.loc[results.index].id.values)
        self.assertFalse(results.isna().any().any())

    def test_baselines(self):
        frame = pd.DataFrame({'date':pd.to_datetime(['2017-01-01','2017-02-01','2018-01-02','2018-03-01']),
                              'id':[1]*4, 'NO3':[2,8,100,120]})
        result = evaluate_year(frame, 'NO3', 2018)
        self.assertEqual(result.seasonal.tolist(), [2,5])
        self.assertEqual(result.station.tolist(), [5,5])

class WeightingTest(unittest.TestCase):
    def test_station_weighting(self):
        from river_atlas import scores
        frame = pd.DataFrame(dict(indicator=['O2']*3, id=[1,1,2], observed=[1,1,7],
                                  station=[1,1,1], seasonal=[1,1,1], forest=[1,1,1]))
        self.assertEqual(scores(frame).loc['O2','forest'], 2)
        self.assertEqual(scores(frame, equal_stations=True).loc['O2','forest'], 3)

class ComparisonTest(unittest.TestCase):
    def test_single_pair(self):
        from river_atlas import compare_months
        frame = pd.DataFrame({'date':pd.to_datetime(['2020-01-03','2020-01-05','2020-01-04']),
                              'id':[1,1,2], 'CL':[5,7,12]})
        d = compare_months(frame,1,2,'CL')
        self.assertEqual(d['mean_difference'],-6)
        self.assertIsNone(d['mean_without_that_month'])

    def test_empty_period(self):
        from river_atlas import compare_months
        with self.assertRaisesRegex(ValueError,'No shared'):
            compare_months(read_data(),1,5,'CL',2000,2001)
