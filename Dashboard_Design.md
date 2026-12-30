# Original Power BI report design

The report definition embedded in the user's PBIX was inspected without opening or modifying the Power BI semantic model. These are the original visual bindings, not reconstructed DAX formulas.

| Page | Visual | Verified fields and aggregation |
| --- | --- | --- |
| App Landscape | Unique number of apps | Distinct count of apps[id] |
| App Landscape | Total review count by last modified date | apps[lastmod]; sum of apps[reviews_count] |
| App Landscape | Rating vs review count | apps[id]; sum of reviews_count; average of apps[rating] |
| Reviews | Average helpful reviews score | Average of reviews[helpful_reviews] |
| Reviews | Average rating by developer response | reviews[developer_answered]; average of reviews[rating] |
| App Reviews | Total reviews rating by developer | apps[developer]; sum of reviews[rating] |
| App Reviews | Average helpful review score by developer | apps[developer]; average of reviews[helpful_reviews] |
| App Reviews | Developer response rate | apps[developer]; average of reviews[developer_answered]; apps[reviews_count] > 500 |

The exact original DAX definitions of helpful_reviews and developer_answered are stored in the binary semantic model and were not extracted. The supplementary validation tests explicit candidate definitions against the original dashboard display, rather than claiming they are the original expressions. The original PBIX is unchanged.

Potential improvements: use readable horizontal bars for long developer names; format response rate as percentage; compare review ratings with count and minimum sample size rather than only sum of stars; use review posted dates for review activity over time; show absolute denominators for response groups. Replace a binary scatter chart with a two-bar comparison. These are proposed improvements, not changes made to the original submitted report.
