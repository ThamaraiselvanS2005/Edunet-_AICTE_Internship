"""Cross-check all station pairs for all indicators in the offline build."""
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

from river_atlas import TARGETS, read_data, station_matches


def main():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=os.getenv("CHROME_PATH"))
        page = browser.new_page()
        page.goto(Path(__file__).with_name("index.html").as_uri())
        results = page.evaluate("""() => codes.map((code, k) => [
          code, ids.map(id => [id, rankStations(samples, id, k).map(r => [
            r.id, r.months, r.dates, [...r.cells.values()].filter(v => v === 2).length
          ])])
        ])""")
        browser.close()

    frame = read_data()
    assert [code for code, _ in results] == TARGETS
    checked = 0
    for code, sites in results:
        assert sorted(site for site, _ in sites) == sorted(frame.id.unique())
        for site, rows in sites:
            expected = station_matches(frame, site, code)
            assert sorted(rows) == sorted([
                [r["station"], r["shared_months"], r["shared_dates"],
                 r["months_with_shared_dates"]] for r in expected
            ]), (site, code)
            checked += len(rows)
    print(checked, "ordered station/indicator comparisons match")


if __name__ == "__main__":
    main()
