"""Local read-only API for the original station data."""
from functools import lru_cache
from typing import Literal
from fastapi import FastAPI, HTTPException, Query
from river_atlas import read_data

app = FastAPI(title='River Atlas', version='0.5.1',
              description='Historical observations only. Units unconfirmed. No water safety classification.')


@lru_cache(maxsize=1)
def dataset():
    return read_data()


@app.get('/stations')
def stations():
    return [{'station':int(s), 'samples':len(r), 'first':r.date.min().date(),
             'last':r.date.max().date()} for s, r in dataset().groupby('id')]


@app.get('/stations/{station}/summary')
def summary(station: int, indicator: Literal['O2','NO3','NO2','SO4','PO4','CL'],
            start: int = Query(2000, ge=2000, le=2021),
            end: int = Query(2021, ge=2000, le=2021)):
    if start > end:
        raise HTTPException(422, 'Start must not exceed end')
    frame = dataset()
    rows = frame[(frame.id == station) & frame.date.dt.year.between(start,end)]
    if rows.empty:
        raise HTTPException(404, 'No samples for this station and period')
    values = rows[indicator].dropna()
    return {'station':station, 'indicator':indicator, 'start':start, 'end':end,
            'samples':len(rows), 'valid':len(values), 'units':None,
            'mean':float(values.mean()) if len(values) else None,
            'annual_means':{str(k):None if v!=v else float(v)
                            for k,v in rows.groupby(rows.date.dt.year)[indicator].mean().items()}}


@app.get('/stations/{station}/compare/{other}')
def paired_summary(station: int, other: int,
                   indicator: Literal['O2','NO3','NO2','SO4','PO4','CL'],
                   start: int = Query(2000, ge=2000, le=2021),
                   end: int = Query(2021, ge=2000, le=2021),
                   same_dates: bool = False):
    """Subtract the second station from the first, weighting shared months equally."""
    from river_atlas import compare_months
    if station == other or start > end:
        raise HTTPException(422, 'Choose distinct stations and ordered years')
    try:
        return compare_months(dataset(), station, other, indicator, start, end, same_dates=same_dates)
    except ValueError as exc:
        raise HTTPException(404, str(exc)) from exc


@app.get('/stations/{station}/matches')
def matches(station: int, indicator: Literal['O2','NO3','NO2','SO4','PO4','CL'],
            start: int = Query(2000, ge=2000, le=2021),
            end: int = Query(2021, ge=2000, le=2021),
            rank: Literal['months','dates'] = 'months'):
    """Rank candidate sites by valid months or exact sampling dates in common."""
    from river_atlas import station_matches
    if start > end:
        raise HTTPException(422, 'Start must not exceed end')
    try:
        return station_matches(dataset(), station, indicator, start, end, rank=rank)
    except KeyError as exc:
        raise HTTPException(404, 'Unknown station') from exc
