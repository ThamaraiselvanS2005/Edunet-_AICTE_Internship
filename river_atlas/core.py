"""Historical monitoring and expanding-window, one-year-ahead evaluation."""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'PB_All_2000_2021.csv'
TARGETS = ['O2', 'NO3', 'NO2', 'SO4', 'PO4', 'CL']
START = 2016


def read_data(source=DATA):
    frame = pd.read_csv(source, sep=';', usecols=['date', 'id', *TARGETS])
    frame['date'] = pd.to_datetime(frame.date, format='%d.%m.%Y', errors='raise')
    if frame[['date', 'id']].isna().any().any() or frame.duplicated(['date', 'id']).any():
        raise ValueError('Expected one dated sample per station and date')
    if not pd.api.types.is_integer_dtype(frame.id) or (frame.id < 1).any():
        raise ValueError('Expected positive integer station IDs')
    for key in TARGETS:
        values = pd.to_numeric(frame[key], errors='raise')
        if not np.isfinite(values.dropna()).all() or (values < 0).any():
            raise ValueError(f'Invalid measurement in {key}')
    return frame.sort_values(['date', 'id']).reset_index(drop=True)


def features(rows):
    angle = rows.date.dt.month * np.pi / 6
    return pd.get_dummies(pd.DataFrame({
        'station': rows.id, 'year': rows.date.dt.year,
        'sin': np.sin(angle), 'cos': np.cos(angle)
    }), columns=['station'], dtype=float)


def evaluate_year(frame, key, year):
    """Fit on earlier years only. No reading from the target year enters training."""
    if key not in TARGETS:
        raise ValueError('Unknown indicator')
    valid = frame.dropna(subset=[key])
    train = valid[valid.date.dt.year < year]
    test = valid[valid.date.dt.year == year]
    test = test[test.id.isin(train.id)]
    if test.empty:
        return pd.DataFrame(columns=['forest', 'seasonal', 'station'])
    x = features(train)
    model = RandomForestRegressor(n_estimators=64, min_samples_leaf=4,
                                  random_state=42, n_jobs=1)
    model.fit(x, train[key])
    result = pd.DataFrame(index=test.index)
    result['forest'] = model.predict(features(test).reindex(columns=x.columns, fill_value=0))
    result['station'] = test.id.map(train.groupby('id')[key].median())
    monthly = train.groupby(['id', train.date.dt.month])[key].median()
    keys = pd.MultiIndex.from_arrays([test.id, test.date.dt.month])
    result['seasonal'] = monthly.reindex(keys).to_numpy()
    result['seasonal'] = result.seasonal.fillna(result.station)
    return result


def backtest(frame):
    output = []
    for key in TARGETS:
        for year in range(START, frame.date.dt.year.max() + 1):
            result = evaluate_year(frame, key, year)
            if result.empty:
                continue
            rows = frame.loc[result.index, ['date', 'id', key]].rename(columns={key: 'observed'})
            rows['indicator'] = key
            output.append(rows.join(result))
    if not output:
        raise ValueError('No eligible test readings with previous station history')
    return pd.concat(output, ignore_index=True)


def scores(results, *, equal_stations=False):
    estimates = results[['forest', 'seasonal', 'station']]
    errors = estimates.sub(results.observed, axis=0).abs()
    if equal_stations:
        station_errors = errors.groupby([results.indicator, results.id]).mean()
        summary = station_errors.groupby(level=0).mean()
    else:
        summary = errors.groupby(results.indicator).mean()
    summary['samples'] = results.groupby('indicator').size()
    return summary.reindex(TARGETS)


