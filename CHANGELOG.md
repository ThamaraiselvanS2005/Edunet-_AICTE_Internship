# River Atlas 0.6.0 · 19 December 2026

- Skip the station list, inspect monthly gaps with arrow keys, and jump to the first or last shared month with Home or End.
- Keep keyboard focus visible after switching from the example, selecting a station pair or reaching the last page of readings.
- Give station finder counts spoken labels and make scrollable data tables reachable by keyboard.
- Add a five-minute usability walkthrough and a structured public feedback form.
- Exercise the offline dashboard in Chromium, Firefox and WebKit. Run automated accessibility checks in Chromium.

# River Atlas 0.5.1 · 19 December 2026

- Apply the Water Blue palette to the dashboard, station finder and comparison views. Keep amber for the second series.
- Improve station label contrast on hover and refresh the screenshots.
- Preserve the reference records, model predictions and matching rules.

## River Atlas 0.5.0 · 19 December 2026

- Use a blue palette with contrasting amber for secondary readings and estimates.
- Find stations with overlapping samples by indicator and date range. Search by ID or name.
- Compare only readings taken on the same date, keeping equal weighting across months.
- Print a comparison summary with dates, sample counts and a sensitivity check.
- Try both matching methods with the two-station example in Import CSV.
- Add Python and local API support for overlap rankings and same-date comparisons.
- Preserve the original comparison default, reference CSVs and historical model results.

## River Atlas 0.4.0 · 18 December 2026

- Compare monthly averages at two stations with equal month weighting and trace the largest difference to dated observations.
- Add station swapping, sensitivity checks, paginated records and a read-only comparison API.
- Accept quoted CSV separators and show the first usable local indicator.

## 0.3.0 · Private review
- Navigate by river kilometre and compare stations over common months.
- Inspect annual points, monthly counts and individual observations.
- Compare model errors with equal station or equal reading weights.
- Add a reproducible case study and offline Manrope typography.
- Import CSV readings locally and report invalid dates, duplicate observations and malformed values.
- Keep private imports separate from historical test scores.
- Restore the original reference dataset and verify the source file hash at build time.
- Provide an installable Python package, read-only local API and executable checks.
- Document data attribution and differences between observed measurements and model estimates.
