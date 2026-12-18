# River Atlas 0.4.0 · Validation record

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
| Accessibility | Automated axe-core checks covered the station, methods, model, comparison and import views. Automated checks cannot replace assistive technology and user testing. |

## Independent calculation

The Python comparison groups dated samples with pandas. The offline app uses JavaScript to group the same samples. The reference fixture checks agreement to four displayed decimal places. The model uses earlier calendar years only. It estimates measurements on known sample dates and cannot predict future monitoring schedules.

## Review boundaries

No measurements were deleted as outliers. No primary unit documentation, real-user testing or public adoption metrics were available. Performance timings are environment-specific. Browser checks were performed in Chromium, with other engines still unverified.
