"""Equal-month comparisons of historical samples."""
from .core import TARGETS


def compare_months(frame, station, other, indicator, start=2000, end=2021):
    """Average each site's observations within month before pairing by year-month."""
    if station == other or start > end or indicator not in TARGETS:
        raise ValueError("Choose different stations, a supported indicator and ordered years")
    df = frame[frame.id.isin([station, other]) & frame.date.dt.year.between(start, end)]
    df = df.dropna(subset=[indicator])
    groups = df.groupby([df.date.dt.strftime('%Y-%m'), 'id'])[indicator]
    means = groups.mean().unstack().reindex(columns=[station, other]).dropna()
    if means.empty:
        raise ValueError("No shared months for this selection")
    counts = groups.size().unstack().loc[means.index]
    delta = means[station] - means[other]
    offset = delta.abs().idxmax()
    return {
        "station": station, "other": other, "indicator": indicator, "start": start, "end": end,
        "shared_months": len(delta),
        "readings": [int(counts[i].sum()) for i in [station, other]],
        "equal_month_means": [float(means[i].mean()) for i in [station, other]],
        "mean_difference": float(delta.mean()),
        "median_difference": float(delta.median()),
        "largest_absolute_gap_month": offset,
        "difference_that_month": float(delta.loc[offset]),
        "mean_without_that_month": float(delta.drop(offset).mean()) if len(delta)>1 else None,
    }
