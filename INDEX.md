# Skill Index

All six skills and workflows currently included in this repository. See the [README](README.md) for setup, example requests, and dependencies.

| Skill or workflow | Short description | Format |
| --- | --- | --- |
| [Demo Script Generator](demo-script-generator/SKILL.md) | Turns conversation history and source artifacts into a linear presenter runbook with setup, copy-ready prompts, evidence-backed expected results, and matching Markdown and PDF files. | Packaged skill |
| [Ingest](ingest.md) | Reads a new source, captures actionable product management insights, creates or updates wiki pages, connects entities and concepts, and updates the wiki index and activity log. | Markdown workflow |
| [Lint](lint.md) | Checks a personal wiki for missing pages, broken links, metadata gaps, stale or duplicate content, and coverage gaps; repairs specified structural issues and reports the rest. | Markdown workflow |
| [Query](query.md) | Answers questions from a personal wiki with page citations and confidence levels, identifies missing coverage, and can save useful new connections back to the wiki. | Markdown workflow |
| [SharePoint News Page Aesthetics](sharepoint-news-page-aesthetics.md) | Guides SharePoint news article design, including headers, publication labels, reading layouts, images, bylines, and suitable web parts. | Markdown design guide |
| [SharePoint Site Aesthetics](sharepoint-site-aesthetics.md) | Guides SharePoint communication site and home page design through section flow, Hero layouts, feature cards, typography, color, imagery, and news placement. | Markdown design guide |

## How the workflows fit together

- **Knowledge wiki:** ingest sources, query the accumulated knowledge, and run lint periodically to maintain it.
- **SharePoint design:** choose the site guide for a home page or the news guide for an individual article.
- **Demo preparation:** use Demo Script Generator when you need a repeatable presenter walkthrough grounded in supplied evidence.

## Supporting files

The Demo Script Generator package also includes:

- [Agent interface metadata](demo-script-generator/agents/openai.yaml): display name, short description, and default invocation prompt.
- [PDF renderer](demo-script-generator/scripts/render_runbook.py): converts text-and-table Markdown runbooks to linked PDFs using ReportLab.

These files support the packaged skill and are not separate skills.

## Maintaining this index

Add an entry whenever a skill or standalone workflow is added, renamed, or removed. Keep descriptions aligned with the instruction files, and link to each skill's entry point. This index catalogs instructions in this repository; personal wiki workflows use the target wiki's own `index.md`.
