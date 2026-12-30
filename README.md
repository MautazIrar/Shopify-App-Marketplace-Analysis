# Shopify App Marketplace Analysis | Power BI

![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=flat-square&logo=powerbi&logoColor=black) ![DAX](https://img.shields.io/badge/DAX-E5B600?style=flat-square)

**Primary analytics tool:** Power BI Desktop (DAX, dashboard analysis)  
**Data source:** Excel

**Mautaz Irar · TripleTen Business Intelligence Analytics academic project**

A three-page Power BI analysis of Shopify app listings, review volume, user ratings, review helpfulness, and developer engagement. The objective is to identify practical marketplace performance indicators for app developers and product teams.

![Original App Landscape report page](App_Landscape_Unique_Apps.webp)

## Business questions

- How are app ratings distributed relative to review volume?
- How many distinct apps are represented in the dataset?
- How does average review rating differ between reviews with and without developer responses?
- Which developers receive high aggregate review scores or show high response rates among apps with more than 500 reviews?
- What additional measures would improve marketplace performance monitoring?

## Key metrics

The original report displays 7,341 distinct apps and an average helpful review score of 5.48. Supplementary analysis of the original Excel workbook confirms those rounded values using explicit candidate definitions.

| Metric | Result |
| --- | ---: |
| Unique apps | 7,341 |
| Individual review rows | 640,633 |
| App-category mappings | 10,164 |
| Category records | 9 |
| Apps with at most 10 listed reviews | 4,812 (65.6%) |
| Apps with more than 500 listed reviews | 256 (3.5%) |
| Reviews with nonempty developer reply | 131,483 (20.5%) |
| Average rating, no reply | 4.782 |
| Average rating, reply present | 4.484 |
| Candidate average helpful review score | 5.478 (5.48 rounded) |

Counts and rates describe the supplied historical training workbook, not the current Shopify marketplace. A listed app's review count and actual extracted review rows are different measures.

## Dashboard walkthrough

### 1. App Landscape

Review volume is concentrated among a small number of listings. Most apps have few reviews, even when their rating is high.

![App rating versus review count](App_Landscape_Rating_vs_Review_Count.webp)

[Review count grouped by app last-modified date](App_Landscape_Modified_Date.webp)

The date plot groups lifetime listed review counts by each app's last modification date. It does **not** measure reviews posted on that date. Use reviews[posted_at] for that alternative question.

### 2. Reviews

![Average rating by developer response](Reviews_Response_Rating.webp)

The average rating for replied-to reviews is approximately 4.48, compared with 4.78 for reviews without replies. This is an observational comparison; it does not imply that replying reduces ratings. Developers may preferentially respond to dissatisfied users.

[Average helpful review score](Reviews_Helpful_Score.webp)

### 3. App Reviews

![Developer response rate for apps with more than 500 reviews](Developer_Response_Rate.webp)

The original report compares developer response rates for apps whose listed review count exceeds 500, together with other developer-level indicators.

- [Total review rating by developer](Developer_Total_Rating.webp)
- [Average helpful review score by developer](Developer_Helpful_Score.webp)

Total rating is the sum of review stars, which reflects both volume and score. It should not be interpreted as average customer satisfaction.

## Tools and methodology

- Power BI Desktop — three report pages, cards, line chart, scatter charts and clustered columns.
- DAX calculated fields — developer_answered and helpful_reviews.
- Excel — four-sheet source workbook.
- Supplementary Python and openpyxl — independent validation after the original project, reading private source data and exporting only aggregate results.
- Conceptual data modeling — app listing, review, category and app-category mapping entities.

[Original visual bindings and design](Dashboard_Design.md) · [Source schema](Data_Dictionary.md) · [Validation findings](Source_Data_Validation.md)

## Business recommendations

1. **Balance rating and review volume.** Track average rating with review counts, minimum sample sizes, and recent review activity.
2. **Create a response strategy.** Monitor reply rates and follow-up resolution, prioritizing low-rated or recurring issues.
3. **Benchmark developers fairly.** Compare response rates within similar review-volume bands; use average score instead of star sum as a satisfaction measure.
4. **Measure review activity by posting date.** Distinguish app modification activity from actual customer review trends.
5. **Improve review usefulness.** Track helpful votes and qualitative themes with permission and privacy safeguards.

These are recommendations based on observed associations, not demonstrated causal effects or realized business improvements.

## Reproduce the supplemental validation

Use Python 3 and the privately retained authorized shopify.xlsx:

```sh
python -m pip install -r requirements.txt
python validate.py /path/to/private/shopify.xlsx
```

- [Validation summary](validation_summary.csv)
- [Developer-reply rating comparison](ratings_by_response.csv)
- [App review-count distribution](apps_by_review_count.csv)

The script reads the workbook locally and writes aggregates only. The original PBIX and workbook are not in this public-facing package because the source contains review authors, review text and replies; the PBIX embeds a data model. Their redistribution rights and privacy implications need review. Exact original DAX expressions and semantic-model relationship settings were not extracted; the verified report visual definitions are documented separately.

## Attribution

Completed as a TripleTen educational project. This is not work commissioned by Shopify and is not an official or current marketplace report. Original dashboard screenshots are retained unchanged, and the supplemental validation is explicitly distinguished from the original submission.

[Publishing instructions](UPLOAD_INSTRUCTIONS.md)
