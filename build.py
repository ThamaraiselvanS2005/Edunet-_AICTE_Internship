"""Build the offline page without rewriting the source CSV."""
from typography import manrope_css
from base64 import b64encode
from hashlib import sha256
from river_atlas.core import ROOT, DATA, TARGETS, read_data, backtest, scores

EXPECTED = '55a9595fc0499692af38d0162187201fd236acb9731c98f415842b83639e4225'


def render(results):
    source = DATA.read_bytes()
    if sha256(source).hexdigest() != EXPECTED:
        raise ValueError('Original CSV changed. Use Import CSV for custom files.')
    predictions = results[['date','id','indicator','forest','station','seasonal']].copy()
    predictions['date'] = predictions.date.dt.strftime('%Y-%m-%d')
    if not set(predictions.indicator).issubset(TARGETS):
        raise ValueError('Unexpected indicator')
    template = (ROOT / 'dashboard.html').read_text(encoding='utf-8')
    stations = (ROOT / 'PB_stations.csv').read_bytes()
    if sha256(stations).hexdigest() != '21e071467aafe478332a6398b0e9b9b93ca3d74215789d41bc2242f2df4a9f09':
        raise ValueError('Unexpected station metadata')
    template = template.replace('/*STATIONS*/', b64encode(stations).decode())
    template = template.replace('/*FONT*/', manrope_css())
    return template.replace('/*SAMPLES*/', b64encode(source).decode()).replace(
        '/*ESTIMATES*/', predictions.to_json(orient='values', double_precision=12))


if __name__ == '__main__':
    results = backtest(read_data())
    (ROOT / 'index.html').write_text(render(results), encoding='utf-8')
    print(scores(results))
