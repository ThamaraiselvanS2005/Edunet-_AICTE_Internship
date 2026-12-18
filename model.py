"""Run the evaluation against the original project data."""
from river_atlas.core import ROOT, TARGETS, read_data, evaluate_year, backtest, scores

if __name__ == '__main__':
    results = backtest(read_data())
    results.to_csv(ROOT / 'predictions.csv', index=False, float_format='%.12g')
    print(scores(results))
