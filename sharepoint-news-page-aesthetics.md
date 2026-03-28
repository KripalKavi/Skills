# SharePoint News Page Aesthetics Guide

Patterns and principles drawn from Microsoft's official SharePoint provisioning templates:
- [contosonews](https://github.com/SharePoint/sp-dev-provisioning-templates/tree/master/tenant/contosonews)
- [theperspective](https://github.com/SharePoint/sp-dev-provisioning-templates/tree/master/tenant/theperspective)
- [contosobrand](https://github.com/SharePoint/sp-dev-provisioning-templates/tree/master/tenant/contosobrand)
- [communications](https://github.com/SharePoint/sp-dev-provisioning-templates/tree/master/tenant/communications)
- [contosoworks](https://github.com/SharePoint/sp-dev-provisioning-templates/tree/master/tenant/contosoworks)
- [GiveAtContoso](https://github.com/SharePoint/sp-dev-provisioning-templates/tree/master/tenant/GiveAtContoso)

> This guide covers **news article pages only** — not home pages, hub pages, or navigation pages.

---

## Page Header

The header is the first design decision on every news article. Microsoft's templates consistently follow these conventions:

### Header Layout Type

| Layout | When to Use |
|--------|-------------|
| `NoImage` | Default for most news articles — clean, typographic, no distractions |
| `ColorBlock` | Brand-forward articles where color reinforces the publication identity |
| `FullWidthImage` | Feature stories with a strong lead photo (used sparingly) |
| `Custom` with image | Stories where a specific image sets scene and context |

**Most common pattern across all templates:** `Custom` header type + `NoImage` layout. This lets you attach a header image to the page (used in news cards/rollups) without actually rendering it as a large banner on the article itself — keeping the reading experience clean.

### Header Text Settings

- **Text alignment**: Always `Center`
- **ShowPublishDate**: `false` across all templates — dates are surfaced by the news rollup, not stamped on the article header
- **ShowTopicHeader**: `true` — used as a publication label or section tag (e.g., *"the perspective"*, *"contoso brand"*, *"communications"*, *"benefits"*)
- **TopicHeader value**: Use the **site or publication name**, not the article category. This creates brand consistency across all articles from the same source.

---

## Page Structure: The Two Tiers

News articles fall into two distinct structural tiers based on content complexity.

### Tier 1: Simple News Article (most common)

Used for announcements, short stories, op-eds, and HR communications.

```
[Custom Header — NoImage layout, centered, topic header shown]
[OneColumn]  ← Text web part (article body)
```

- One section, one column, one web part
- All 11 articles in *the perspective* and most in *contosoworks* follow this pattern
- Keeps the reader focused on the words

### Tier 2: Rich News Article (feature stories, reports)

Used for trip reports, major announcements, and data-rich content.

```
[Custom Header — with header image, centered, topic header shown]
[OneColumn — Neutral background]  ← People web part (author/team)
[TwoColumnLeft]                   ← Text (narrative) | Text (data/table)
[OneColumn]                       ← Image Gallery (supporting photos)
[TwoColumn]                       ← Text (highlight 1) | Text (highlight 2)
[TwoColumn]                       ← Image | Text (caption/narrative)
[TwoColumn — Neutral background]  ← Data/metrics | Embedded file (PowerPoint)
```

The Singapore trip report from the *communications* template is the reference example for this pattern.

---

## Section Layouts on News Pages

### `OneColumn`
- Standard layout for article body text
- Apply **Neutral background emphasis** to create visual callout zones (e.g., author bio, key stats, pull quotes)
- Use as a separator between major narrative blocks

### `TwoColumnLeft` (asymmetric — wide left)
- Left column carries the primary narrative text
- Right column holds supporting data, a table, or a secondary text block
- Good for articles that need to compare or contrast two ideas side-by-side

### `TwoColumn` (symmetric)
- Equal columns for parallel content: two images, two stats blocks, two outcome statements
- Used in the middle and lower sections of rich articles — not at the top

**Never use `ThreeColumn` or `OneColumnFullWidth` on news article pages.** These section types belong on home and hub pages. News articles read linearly — wide layouts disrupt the flow.

---

## Web Parts: What to Use and How

### Text
- The **primary and often only web part** on a news article page
- Body copy should be standard paragraph size — no XXXLarge or XLarge headers inside articles
- Use bold or slightly larger text for lead paragraphs, not for section headers within the article
- Keep text web parts focused: one idea per web part makes sections easier to reorder

### Image
- Place **after** the relevant text block, not before — text leads, image reinforces
- Use full-column-width images for landscape photography
- In two-column layouts, an image in one column should align vertically with the narrative in the other column
- Store all images in `/SiteAssets/SitePages/[page-name]/` — one subfolder per article

### Image Gallery
- Use when an article has **3 or more supporting photos** (e.g., event recap, trip report)
- Place as a standalone `OneColumn` section between narrative sections — not embedded inside a text column
- Keeps photos from cluttering the reading flow while still surfacing them prominently

### People
- Use at the **top of the article** (first section, Neutral background) for bylines, author bios, or team spotlights
- Particularly effective for leadership announcements and profile pieces
- One People web part per article — don't repeat it

### File Viewer (PowerPoint embed)
- Use at the **bottom of the article** — summary content, not lead content
- Always pair with a text section that explains what the file contains
- Apply a Neutral background to the section containing the file viewer to visually distinguish it from the narrative

### Spacer
- Use sparingly on news articles — section padding handles most spacing needs
- If needed, keep to 16px

### Web Parts to Avoid on News Pages
- **Hero** — belongs on home pages only
- **News rollup** — belongs on hub/home pages, not inside articles
- **Quick Links** — disrupts reading flow; use inline hyperlinks in text instead
- **Events** — belongs on hub and navigation pages

---

## Header Images

Even when using `NoImage` layout (so the image isn't shown as a banner), always attach a header image to every news page. This image appears in:
- News rollup cards on the home page
- News Hero web parts
- Search results and Viva Connections cards

**Requirements for header images:**
- Landscape orientation, minimum 1920×1080px
- High-quality photography — people, environments, or products in context
- Store in `/SiteAssets/SitePages/[page-name]/` alongside article images
- Set focal point (`TranslateX` / `TranslateY`) to keep the subject visible when cropped

---

## Topic Headers: Publication Branding

The `TopicHeader` field is one of the most impactful — and most overlooked — settings on a news page.

**Use it as the publication or site name**, not as an article tag:

| Template | TopicHeader Value |
|----------|-------------------|
| theperspective | `"the perspective"` |
| contosobrand | `"contoso brand"` |
| communications | `"communications"` |
| contosoworks | `"benefits"` / `"hr"` |

This appears as a small label above the article title in the header, giving readers instant context for which publication or team produced the content. Every article in a given site should use the **same** TopicHeader value — consistency builds recognition.

---

## Neutral Background Sections

Apply `BackgroundEmphasis: Neutral` (light gray fill) to sections that need visual separation without adding a heavy border or break. Common uses:

- Author/People section at the top of a rich article
- Key metrics or data tables mid-article
- Embedded files (PowerPoint, documents) at the bottom
- Pull quotes or callout text

Never apply Neutral background to the primary narrative body — reserve it for supplementary content.

---

## Article Page Checklist

Before publishing a SharePoint news article:

- [ ] Header type set to `Custom`, layout `NoImage` (or `ColorBlock` for brand articles)
- [ ] Header image attached (landscape, 1920×1080px minimum), even if not displayed as banner
- [ ] `ShowTopicHeader` enabled with the site/publication name
- [ ] `ShowPublishDate` disabled
- [ ] Text alignment set to `Center` in header
- [ ] Body uses `OneColumn` sections for clean reading flow
- [ ] `Neutral` background applied to author, data, or callout sections
- [ ] Images placed after (not before) their related text
- [ ] Image Gallery used if 3+ photos are present
- [ ] No Hero, News rollup, or Quick Links web parts on the page
- [ ] All images stored in `/SiteAssets/SitePages/[page-name]/`

---

## Quick Reference: News Article Templates

### Standard Article
```
[Custom Header — NoImage, Center, TopicHeader: "publication name", ShowPublishDate: false]

[OneColumn]
  └── Text (article body)
```

### Rich Feature Article
```
[Custom Header — with header image, NoImage layout, Center, TopicHeader shown]

[OneColumn — Neutral background]
  └── People (author/team)

[TwoColumnLeft]
  ├── Text (narrative lead)
  └── Text (data or supporting detail)

[OneColumn]
  └── Image Gallery (3+ photos)

[TwoColumn]
  ├── Text (highlight or outcome)
  └── Text (highlight or outcome)

[TwoColumn — Neutral background]
  ├── Text (summary or metrics)
  └── File Viewer (PowerPoint or document)
```

---

*Sources: Microsoft SharePoint provisioning templates — [theperspective](https://github.com/SharePoint/sp-dev-provisioning-templates/tree/master/tenant/theperspective), [contosobrand](https://github.com/SharePoint/sp-dev-provisioning-templates/tree/master/tenant/contosobrand), [communications](https://github.com/SharePoint/sp-dev-provisioning-templates/tree/master/tenant/communications), [contosoworks](https://github.com/SharePoint/sp-dev-provisioning-templates/tree/master/tenant/contosoworks), [GiveAtContoso](https://github.com/SharePoint/sp-dev-provisioning-templates/tree/master/tenant/GiveAtContoso)*
