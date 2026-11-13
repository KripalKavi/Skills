# Skills

Reusable instructions for AI assistants, maintained by Kripal Kavi. This collection covers personal knowledge wikis, SharePoint page design, and presenter demo runbooks.

**[Browse the complete skill index](INDEX.md)** for descriptions and links to all six skills and workflows.

## Choose a workflow

| What you want to do | Start here |
| --- | --- |
| Add an article, podcast, book, or talk to a personal wiki | [Ingest](ingest.md) |
| Answer a question from material already in a wiki | [Query](query.md) |
| Check a wiki for broken links, missing metadata, and coverage gaps | [Lint](lint.md) |
| Plan the layout of a SharePoint home or communication site page | [SharePoint Site Aesthetics](sharepoint-site-aesthetics.md) |
| Design a SharePoint news article | [SharePoint News Page Aesthetics](sharepoint-news-page-aesthetics.md) |
| Turn a conversation and source files into a presenter runbook | [Demo Script Generator](demo-script-generator/SKILL.md) |

## Get started

Clone the repository, or open the linked Markdown file for the workflow you need:

```sh
git clone https://github.com/KripalKavi/Skills.git
cd Skills
```

This repository contains two formats:

- **Standalone Markdown workflows and guides:** the five Markdown instruction files at the repository root. Ask an assistant to read the relevant file and apply it to your task. Slash commands require registration in your assistant; cloning this repository alone does not register them.
- **Packaged skill:** `demo-script-generator/` contains a `SKILL.md`, assistant interface metadata, and a supporting Python script. Use your assistant's supported skill installation mechanism, or supply the complete directory and ask it to follow `SKILL.md`.

Give the assistant the required inputs, access to the working files, and a destination for its outputs. The instructions describe the workflow; connected services and credentials are configured separately.

## Example requests

Use these after supplying the relevant instruction file and inputs. Replace the angle-bracketed placeholders.

**Ingest a source**

> Read ingest.md and add <source URL or file> to the wiki at <wiki path>. Follow that wiki's CLAUDE.md and connect the new material to existing pages.

**Ask a grounded question**

> Read query.md and use the wiki at <wiki path> to answer: <question>. Link to supporting pages and identify gaps in coverage.

**Check wiki health**

> Read lint.md and check the wiki at <wiki path>. Report issues by severity and apply the structural fixes described in the workflow.

**Design a SharePoint page**

> Read sharepoint-site-aesthetics.md and propose a communication site home page for <audience and purpose>, including section layouts, web parts, and image needs.

For a news article, use `sharepoint-news-page-aesthetics.md` and provide the article draft, publication name, and available images.

**Prepare a demo**

> Use demo-script-generator/SKILL.md to turn this conversation and <source files> into a presenter runbook for <audience>. Include setup, copy-ready prompts, expected results, and checks. Deliver matching Markdown and PDF files to <output folder>.

## Inputs and requirements

### Personal wiki workflows

[Ingest](ingest.md), [Query](query.md), and [Lint](lint.md) assume an existing personal wiki with an `index.md` and content directories. Ingest also reads the wiki's `CLAUDE.md` for schemas and conventions; ingest and lint use its `log.md`.

The workflows are tailored to a senior product management audience at Microsoft. Adapt that editorial context to your own audience before reuse. This repository contains the instructions; the wiki, its schema, and its source documents must be supplied separately.

Run them in the target wiki's context. The wiki's `index.md` is separate from this repository's [skill index](INDEX.md).

Ingest creates and updates pages. Query can save useful new connections to the wiki. Lint applies specified structural repairs and flags content issues for review. Give the assistant write access when you want those changes applied.

### SharePoint design guides

The two aesthetics guides provide layout and styling guidance derived from Microsoft provisioning templates. Supply the intended page type, audience, content, branding, and images. Applying a design in SharePoint requires the appropriate editing tools and site permissions.

Use the site guide for home and navigation-oriented pages, and the news guide for article pages; their layout recommendations differ.

### Demo Script Generator

Supply the relevant conversation, source files, audience, platform, and output destination. The skill verifies evidence, arranges a linear walkthrough, and delivers matching Markdown and PDF runbooks.

The bundled [PDF renderer](demo-script-generator/scripts/render_runbook.py) requires Python 3 and ReportLab:

```sh
python -m pip install reportlab
python demo-script-generator/scripts/render_runbook.py "Demo.md" "Demo.pdf"
```

The renderer supports text, headings, lists, tables, links, blockquotes, and fenced prompts. Images, diagrams, and HTML blocks need a different renderer. The skill also requires rendering the PDF pages to images and reviewing their layout; that inspection uses a separate PDF rendering tool.

## Repository layout

```text
.
├── README.md
├── INDEX.md
├── ingest.md
├── query.md
├── lint.md
├── sharepoint-site-aesthetics.md
├── sharepoint-news-page-aesthetics.md
└── demo-script-generator/
    ├── SKILL.md
    ├── agents/
    │   └── openai.yaml
    └── scripts/
        └── render_runbook.py
```

## Adding or updating a skill

1. Give the instructions a clear purpose, required inputs, workflow, and expected outputs.
2. Keep scripts and metadata with their packaged skill, and document dependencies.
3. Add or update the skill's entry in [INDEX.md](INDEX.md) and the task table above.
4. Check relative links and try a representative task before sharing a change.

Keep customer content, credentials, and generated demo artifacts in their intended working locations.
