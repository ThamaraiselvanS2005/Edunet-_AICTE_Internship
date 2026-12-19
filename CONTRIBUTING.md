# Contributing to River Atlas

## Try a three-row import

Open [the dashboard](https://river-atlas-thamaraiselvan.cifera-3832.chatgpt.site) or the local `index.html`. Save this fictional example as `sample.csv` and choose **Import CSV**.

```csv
id,date,O2,NO3
1,2020-01-05,8.0,1.1
1,2020-01-19,10.0,
1,2021-01-05,6.0,1.4
```

Choose station 1. The 2020 oxygen average should be 9.0. For nitrate, only one reading contributes in 2020. A blank must never become a zero. Restore the river data when finished.

If anything differs, [open an issue](https://github.com/ThamaraiselvanS2005/river-atlas/issues/new/choose) with the steps, version and result. Use invented rows for custom imports. Keep real monitoring files, personal details and credentials out of public reports. [Report security concerns privately](SECURITY.md).

## Make a change

Fork the project, clone your fork and branch from current `main`. For a documentation correction, preview the changed Markdown and check its links. For code changes, use Python 3.12 from the repository root.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt playwright
python -m pip install -e . --no-deps
python -m unittest -v
```

On Windows PowerShell, activate with `.\.venv\Scripts\Activate.ps1` instead of the source command.

| Change | Where to work | Evidence to include |
| --- | --- | --- |
| Import or layout | `dashboard.html`, `check_browser.py` | A small example, keyboard steps and narrow-screen result |
| Paired months | `river_atlas/pairs.py`, `test_model.py` | Station order, month counts and expected difference |
| Predictions | `river_atlas/core.py`, `test_model.py` | Errors and sample counts by indicator and year against both baselines |
| Local API | `api.py`, `test_api.py` | Expected response and an invalid-input case |

For changes that affect the offline page, regenerate it and run the browser checks.

```sh
python build.py
python -m playwright install chromium
python check_browser.py
```

Commit the generated `index.html` with its source when it changes. Preserve both reference CSVs byte for byte. Report a questionable observation with its station ID, date and source column. Keep training dates earlier than each test year and leave the final test period out of tuning.

## Submit for review

Open a focused pull request against `main`. Explain what a user can now do, include a regression test for changed behavior, and list any checks you skipped. See [validation notes](VALIDATION.md). Submit only work you can share under the [project terms](README.md#license-and-reuse). Discuss the result and the evidence respectfully. Give contributors credit and keep personal information private.

## Help without writing code

Try [the five-minute comparison](USABILITY.md). A useful report explains the first step where the result differed from your expectation. Search existing issues before filing another. You can also test with keyboard navigation or a screen reader and describe which labels were unclear.

## Browser checks

Install the browsers with `python -m playwright install --with-deps chromium firefox webkit`. Set the BROWSER environment variable to chromium, firefox or webkit before running `python check_browser.py` and `python check_access.py`. To include automated accessibility rules, install axe-core using `npm install --no-save --ignore-scripts --package-lock=false axe-core@4.14.1` in a temporary directory and set AXE_PATH to the absolute path of node_modules/axe-core/axe.min.js. The library is used only during testing.
