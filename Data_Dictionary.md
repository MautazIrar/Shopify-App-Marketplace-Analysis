# Source workbook data dictionary

Four sheets were verified in the supplied workbook. Counts exclude headers.

| Sheet | Rows | Columns | Analytical role |
| --- | ---: | ---: | --- |
| apps | 7,341 | 8 | App listing attributes and reported review counts |
| reviews | 640,633 | 8 | Individual review records |
| apps_categories | 10,164 | 2 | App-to-category mapping |
| categories | 9 | 2 | Category lookup |

## Exact workbook headers

- **apps**: id, developer, rating, reviews_count, description, tagline, pricing_hint, lastmod.
- **reviews**: app_id, author, rating, posted_at, body, helpful_count, developer_reply, developer_reply_posted_at.
- **apps_categories**: app_id, category_id.
- **categories**: id, title.

## Conceptual joins

```mermaid
flowchart LR
 A["apps (id)"] --> R["reviews (app_id)"]
 A --> B["apps_categories (app_id, category_id)"]
 C["categories (id)"] --> B
```

These are candidate workbook joins and conceptual roles. The PBIX diagram metadata confirms the tables are present; actual semantic-model relationship settings were not verified.

## Publication restrictions

The workbook includes reviewer author names, review text, and developer reply text. The PBIX contains an embedded data model and may contain those same records. Neither file is republished in this package. Keep them private pending permission, privacy review, and any necessary sanitization. Aggregate outputs contain no individual review records.
