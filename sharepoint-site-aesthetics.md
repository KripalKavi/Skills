# SharePoint Site Aesthetics Guide

Patterns and principles drawn from the [GiveAtContoso provisioning template](https://github.com/SharePoint/sp-dev-provisioning-templates/tree/master/tenant/GiveAtContoso) — one of Microsoft's official reference designs for SharePoint communication sites.

---

## Page Structure & Section Flow

A well-designed SharePoint page follows a deliberate top-to-bottom rhythm. The GiveAtContoso home page demonstrates this pattern:

| Order | Section Type       | Purpose                                      |
|-------|--------------------|----------------------------------------------|
| 1     | OneColumnFullWidth | Hero — full-bleed visual impact              |
| 2     | TwoColumnRight     | Introduction — headline + supporting text    |
| 3     | OneColumnFullWidth | Visual divider — thin horizontal image       |
| 4     | OneColumn          | Spacer — breathing room between sections     |
| 5     | ThreeColumn        | Feature cards — icon + label + CTA           |
| 6     | OneColumn          | News feed — recent content grid              |

**Key principle:** Move from wide/impactful (Hero) → contextual (intro) → structural divider → scannable features (cards) → dynamic content (news). Never start with dense text or a narrow column.

---

## Section Types & When to Use Them

### `OneColumnFullWidth`
- Use for Hero web parts and full-bleed image dividers
- Spans edge-to-edge with no side padding
- Creates visual anchors at the top and between major sections

### `TwoColumnRight` (asymmetric)
- Left column: large headline or bold statement
- Right column: supporting paragraph or description
- Apply a **soft background** to distinguish intro sections from the rest of the page
- Ideal for mission statements, program descriptions, or "About this site" content

### `ThreeColumn`
- Equal-width columns for feature cards
- Best for presenting 3 parallel concepts (e.g., Donate / Volunteer / Match)
- Each column follows the same pattern: icon image → centered heading → CTA link

### `OneColumn`
- Use for the News web part, standalone text blocks, and spacers
- Provides readable line length for body content

---

## Web Parts: Which to Use and How

### Hero
- **Always the first web part** on a communication site home page
- Use **carousel layout** with 3–5 items
- Each item needs: a high-quality image, a short title, and a "Learn more" CTA
- Disable auto-rotation — let users control pacing
- Content examples: key initiatives, announcements, campaigns

### Text
- Follow a strict typographic hierarchy:
  - **XXXLarge** — page or section title (used once per section)
  - **XLarge** — subheadings or program descriptions
  - **Medium** — body copy and supporting detail
- Center-align text in feature card columns; left-align in wide text sections
- Keep text web parts short — they support the visuals, not replace them

### Image
- Two distinct uses:
  1. **Decorative divider**: A thin, full-width image (e.g., 3400×6px) between major sections — creates a clean visual break without a hard border
  2. **Feature icon**: Small, centered icons inside feature card columns representing each topic (donate, volunteer, match)
- Store all image assets in `/SiteAssets/`

### Spacer
- Use after dividers and before feature sections to add vertical breathing room
- 16px is sufficient for standard spacing
- Enable **auto-hide** so the spacer collapses gracefully on mobile

### News (Grid Layout)
- Place at the **bottom of the home page** as a dynamic content anchor
- Use **GridNews layout** — displays items as a visual card grid
- Show 4 items; disable auto-rotation
- Suppress chrome (no web part title/border) — let it blend into the page

---

## Visual Design Principles

### Color
- Anchor the site with **1–2 brand accent colors** used consistently in headers, dividers, and CTAs
- GiveAtContoso uses teal (`#017e9d`) as primary and purple (`#864B7A`) as accent
- Background sections use a **soft/neutral fill** (not white) to signal a distinct content zone without harsh contrast

### Typography
- Use **3 font size levels maximum** per page (XXXLarge, XLarge, Medium)
- Never use bold large text for body content — reserve scale for hierarchy
- Headings in feature columns should be centered; body text in wide columns should be left-aligned

### Spacing & Rhythm
- Sections should breathe — use Spacer web parts deliberately between sections
- Divider images provide a visual rest point without wasted whitespace
- Avoid stacking multiple text-heavy sections back to back; interleave with images or structural elements

### Imagery
- Every major section has a corresponding image — no text-only pages on the home page
- Hero images: full-bleed, high-resolution, people or environments (not logos or clipart)
- News article pages: always set a **custom header image** — never use the default page header
- Icons in feature cards should be simple, line-style or flat — consistent in style across all columns

---

## News & Interior Pages

### Promoted News Articles
- News articles should have **custom header images** set at the page level (not embedded inside the body)
- Body content is a single `OneColumn` section with a Text web part — keep it focused
- Titles should be human and specific: *"Why I Donate to Charities"* not *"Giving Program Update Q3"*
- Promote 3 articles minimum to populate the home page News grid

### Interior Content Pages (non-news)
- Use `OneColumn` layout with a Text web part followed by a relevant Image web part
- Image appears **below** the text — text leads, image reinforces
- No complex multi-column layouts on interior pages — simplicity aids reading

---

## Comments & Engagement

- **Disable comments** on home pages and campaign landing pages — these are broadcast surfaces, not discussion threads
- Comments can be enabled selectively on news articles where employee feedback is desired

---

## Quick Reference: Home Page Template

```
[OneColumnFullWidth]  ← Hero carousel (3–5 items, auto-rotate off)
[TwoColumnRight]      ← Program title (XXXLarge) | Description (XLarge), soft background
[OneColumnFullWidth]  ← Thin divider image (full-width, ~6px tall)
[OneColumn]           ← Spacer (16px, auto-hide on)
[ThreeColumn]         ← Icon + heading + "LEARN MORE" | (repeat x3)
[OneColumn]           ← News web part, GridNews layout, 4 items, no chrome
```

---

## Anti-Patterns to Avoid

| Avoid | Do Instead |
|-------|------------|
| Starting a page with a text block | Start with a Hero or full-width image |
| Using the same column layout for every section | Vary between full-width, two-column, and three-column |
| Stacking multiple text sections | Break up text with images, dividers, or spacers |
| Auto-rotating Hero or News carousels | Disable auto-rotate; give users control |
| Leaving the default page header on news articles | Set a custom header image on every news page |
| Using 4+ font size levels | Stick to XXXLarge → XLarge → Medium |
| Overcrowding feature cards with text | Icon + short heading + one CTA link only |
| Enabling comments on campaign pages | Reserve comments for news articles only |

---

*Source: [SharePoint/sp-dev-provisioning-templates — GiveAtContoso](https://github.com/SharePoint/sp-dev-provisioning-templates/tree/master/tenant/GiveAtContoso)*
