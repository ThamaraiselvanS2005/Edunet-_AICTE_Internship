# How the sampling calendar changed the design

A visitor comparing two annual averages needs to know which months contributed. The source records vary from a few observations a year to roughly monthly visits. At station 14 there are 259 dissolved oxygen readings. A yearly trend alone hides that variation.

## A reproducible finding

Vinnytsia and station 13 share 147 year-months with dissolved oxygen data. Restricting the comparison to those months moves the Vinnytsia average from 8.9123 to 8.6088. Nothing about the actual water changed during that interaction. The selection changed.

This finding motivated the comparison switch, monthly counts and underlying data table. The comparison keeps each reading at its original weight. It cannot remove differences in sampling time within a month.

## Reference products and choices

- [USGS Water Data graphs](https://waterdata.usgs.gov/blog/wdfn-data-graphs/) support comparing series for a selected date range. River Atlas puts one indicator on one scale and compares sites or a historical estimate. This avoids implying that different chemical measures share a unit.
- [Environment Agency Water Quality Explorer](https://environment.data.gov.uk/dataset/8034d47a-ba8a-4978-aca0-bd5d6e870536) organises records around sampling locations. The Southern Bug archive provides river kilometres. A station list ordered by distance makes that information usable without inventing geographic coordinates.

## Testing the model

Six random forests were compared against two median baselines for each of six test years. Nitrite is the strongest warning against assuming a more complex model always wins. The station median scored 0.1168 mean absolute error against 0.1947 for the forest. Both station and reading weighting favour the simpler baseline on this indicator.

## Review status

The tests cover software behaviour and calculations. No external user study or adoption claim is included. For a usability study, ask participants to find a pair of stations that do not overlap, explain the nitrate and nitrite results, and identify a period with partial observations. Record where they hesitate before offering hints.

## Version 0.4 · The records behind the average

The first comparison matched year and month but counted each observation separately. Station 14 contributed 150 readings and station 13 contributed 149. Months with more visits had more influence. The new panel estimates a different quantity, the mean of the 147 within-month differences. The annual chart remains available so readers can distinguish these answers.

For each shared year-month, average the available readings separately at the two sites. Subtract the second average from the first, then calculate the mean and median across those differences. Positive values indicate higher readings at the first station. Swapping stations reverses the sign.

The arithmetic mean difference is +0.0791 and the median difference is +0.3000. On 8 December 2009, both sites were sampled and the readings differed by −53.4. Removing that one month for a sensitivity check changes the mean to +0.4454. This does not show the reading was wrong. We retained it and made the observation accessible in one click. See [NIST guidance on investigating unusual observations](https://itl.nist.gov/div898/handbook/eda/section3/eda35h.htm).

## Version 0.5 · What changes when the dates match?

The original selector asked readers to choose a second station before knowing whether any observations overlapped. The finder shows the sampling calendar before the choice. Stations with no usable overlap stay visible so readers can see why they cannot be selected. The counts remain readable without interpreting colors.

The two filters answer different questions. The first uses every valid observation in a month shared by both sites. The second discards dates without a counterpart and recalculates the monthly means. A month can survive this filter but contribute fewer readings.

| Dissolved oxygen at stations 14 and 13 | Shared months | Same dates only |
| --- | ---: | ---: |
| Station 14 readings | 150 | 141 |
| Station 13 readings | 149 | 141 |
| Months compared | 147 | 139 |
| Mean difference | +0.0791 | +0.0964 |
| Median difference | +0.3000 | +0.3000 |
| Mean without December 2009 | +0.4454 | +0.4840 |

Here the extreme observation matters more to the mean than changing the calendar rule. Both stations were sampled on 8 December 2009, so stricter matching retains that observation. Neither filter resolves whether the source value is correct.

A useful usability test is to ask a reader why 141 shared dates produce 139 monthly differences. Watch whether they can find the original readings without prompting. This is a proposed test, not a reported user study.

### Limitations

The comparison describes these sampled months only. It does not adjust for station placement, time of day, collection technique, weather, flow or serial dependence. No hypothesis test is implied. The source file has no confirmed measurement units. Even a pair sampled on the same date may represent different conditions.
