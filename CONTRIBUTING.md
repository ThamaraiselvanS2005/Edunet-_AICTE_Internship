# Contributing

Try a small example and describe the steps needed to reproduce the problem. Include your browser or Python version and what you expected. Never attach confidential monitoring records. Use fictional rows or a station ID from the reference study.

For code changes, branch from the latest main, keep the change focused, and include a regression test. Edit dashboard.html and run python build.py to regenerate index.html. Do not edit the reference CSV. Follow the README to run the test suite.

For model changes report errors by indicator and test year with sample counts. Keep the split chronological. Compare with both baselines, report regressions and avoid tuning on the final test period.

If you used this in a course or research workflow, tell us what you tried, how many people used it if known, and what failed. Say explicitly whether you permit public attribution.
