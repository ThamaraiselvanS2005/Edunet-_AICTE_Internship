# River Atlas 0.6.0 · Validation record

## What to reproduce

Run the commands in the README from a clean Python 3.12 environment. The results below describe local tests before publication.

| Check | Evidence |
|---|---|
| Reference files | build.py verifies both SHA-256 digests. The download test separately hashes the original CSV. |
| Statistical behaviour | test_model.py covers missing values, station history, future-data isolation, weighting, single-month results and no overlap. |
| Read-only API | test_api.py checks station counts, means, reference differences and invalid requests. |
| Browser parity | check_browser.py compares the guided case against Python, checks swaps and non-overlap, switches all stations and indicators and tests exports. |
| Import handling | Invalid dates, duplicate observations, blank measurements, quoted separators and a 10,000-row fixture are exercised locally. Records are paginated 50 at a time. |
| Privacy | The browser test records requests during the local import sequence. No analytics or remote font calls are required. |
| Visual review | Desktop and mobile layouts were inspected in Chromium. The comparison was checked at 320, 390 and 1440 CSS pixels. |
| Accessibility | Automated axe-core checks covered the station view, station finder and same-date comparison in this build. Automated checks cannot replace assistive technology and user testing. |

## Calendar checks

Run `python check_calendar.py` after building the dashboard to compare all 2,772 ordered station and indicator combinations between Python and JavaScript. The check covers shared months, shared dates and distinct months containing shared dates.

`test_matches.py` covers zero readings, missing values, leap day, months with multiple paired dates, reversed station order, invalid requests and the reference fixture. The browser suite exercises ranked search, a no-result query, keyboard dismissal, mode switches, swapping stations, the print content and local imports with and without matching dates. It checks that no network request occurs during the import sequence.

## Independent calculation

The Python comparison groups dated samples with pandas. The offline app uses JavaScript to group the same samples. The reference fixture checks agreement to four displayed decimal places. The model uses earlier calendar years only. It estimates measurements on known sample dates and cannot predict future monitoring schedules.

## Review boundaries

No measurements were deleted as outliers. No primary unit documentation, real-user testing or public adoption metrics were available. Performance timings are environment-specific. The v0.6.0 browser and keyboard checks passed in Playwright Chromium, Firefox and WebKit on Linux. WebKit is useful for compatibility checks. A separate check on Safari hardware remains open.

## Keyboard and accessibility evidence

Run `python check_access.py` under each browser engine as described in [the contributor guide](CONTRIBUTING.md). The suite follows the skip link, opens and dismisses both dialogs, checks focus after starting a comparison, moves between shared months and checks the narrow layout. The station finder now derives the accessible name from its visible label and counts, with additional text identifying the units.

Axe-core 4.14.1 reported no violations for the selected WCAG A and AA rules in seven Chromium states (stations, import, finder, comparison, model tests, methods and narrow comparison). Automated checks cover only part of accessibility. Screen reader usability, interpretation of the results and experience on physical devices still need human review. Use the [walkthrough](USABILITY.md) to record actual observations.
