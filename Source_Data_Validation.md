# Source validation

The original workbook was inspected locally, and the Power BI report definition was read from the supplied PBIX. The following independent checks reproduce the displayed figures to their visible precision.

| Item | Report display | Independent check |
| --- | --- | --- |
| Distinct apps | 7.341K | 7,341 unique nonblank app IDs |
| Average helpful score | 5.48 | 5.478314 using the candidate formula rating × (1 + helpful_count) |
| Rating when developer_answered = 0 | ~4.78 | 4.782229 across 509,150 reviews without a nonempty reply |
| Rating when developer_answered = 1 | ~4.48 | 4.484116 across 131,483 reviews with a nonempty reply |

Candidate developer_answered definition: 1 when developer_reply is nonempty after trimming, otherwise 0. In the workbook, all nonempty replies have reply dates and no blank replies have reply dates. The helpful-score candidate matches at displayed precision. This does not prove the exact original DAX calculated-column expressions.

## Data checks and limitations

- 7,341 app records and 7,341 distinct nonblank IDs; no duplicate app IDs.
- 640,633 review records; no unmatched app ID references.
- 2,286 apps with zero listed reviews; 2,526 with 1–10; 1,659 with 11–100; 614 with 101–500; 256 above 500.
- Overall response rate is 20.5239% across review records. The per-developer filtered chart is a separate analysis.
- The comparison of replied and unreplied reviews is unadjusted; confounding and selection effects may explain the difference.
- Original semantic model and exact DAX not extracted. The PBIX report definitions do confirm the aggregation choices and filter threshold.
- Raw reviewer information and text are not published. Dataset permissions have not been independently verified.

See [validation script](validate.py), [validation summary](validation_summary.csv), and [rating comparison](ratings_by_response.csv).
