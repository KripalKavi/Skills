---
name: demo-script-generator
description: "Create or update a clear, linear demo instruction script from conversation history and source artifacts, including setup, data pointers, copy-ready prompts, and evidence-backed expected results. Deliver matching Markdown and PDF files. Use for demo runbooks and presenter walkthroughs, not for executing the demo or creating a video."
---

# Demo Script Generator

Turn an existing conversation into a runbook a presenter can follow without reconstructing the conversation. Always deliver **two matching files: `<Demo Name>.md` and `<Demo Name>.pdf`**.

## 1. Recover the intended demo

- Read the available conversation history, prioritizing the latest user corrections. Identify the demo's purpose, audience, platform, source artifacts, requested workflow, sample prompts, and outputs.
- Resolve references such as "those files," "the prompt," and "the account" to specific artifacts. Exclude unrelated earlier exercises unless the user includes them.
- Use available conversation-reading tools when necessary to retrieve missing context from this chat. Do not invent unavailable history or browse unrelated chats. If a necessary detail cannot be recovered, ask one focused question; otherwise proceed with clearly marked assumptions.
- Reuse the user's latest approved prompts. Preserve wording when exact reuse is requested; otherwise make only the changes needed for clarity, supplied inputs, and a repeatable demonstration. Do not silently restore a longer prompt the user asked to simplify.
- Distinguish requests from completed work. An attempted upload, inaccessible link, or earlier assistant claim is not proof of a usable artifact.

## 2. Verify sources and expected results

- Locate the raw data, source documents, archives, guides, inventories, and existing outputs referenced in the conversation. Check local files exist and use authorized connectors for remote sources when available.
- Read the evidence needed to establish each demo step's inputs and expected results. Guides and manifests help locate evidence but do not replace the underlying source for disputed facts, calculations, or status changes.
- Preserve the difference between source records, navigation guides, and generated outputs. Report source counts accurately; a guide is not another interaction record. Do not ingest a prior generated answer as independent customer evidence.
- Record dates, relevant source identifiers, dependencies, and material limitations. Use the latest source-supported status for current-state questions and the appropriate historical record for "as of" questions.
- When a claim changes across records, verify the later evidence before calling it current or unresolved. Keep targets, estimates, observations, proposals, agreed terms, and recommendations distinct.
- Mark fictional datasets explicitly. Do not enrich fictional people or organizations with real-world profiles.
- If evidence is inaccessible, name the gap and provide a source-access prerequisite. Do not pretend to have read it, invent URLs, or prescribe a factual expected answer that depends on it. Observable output structure can still be specified.

## 3. Design one linear walkthrough

Order steps by dependencies, not by the order of every experiment in the conversation:

1. State the demo objective and intended audience.
2. Locate and prepare the source files.
3. Confirm access to the intended platform, account, and destination.
4. Create or update the target resource using the recovered creation prompt.
5. Verify the resource is ready.
6. Run the requested test prompts in a useful sequence.
7. Inspect outputs and close the demonstration.

Adapt this sequence to the actual demo. Do not force a knowledge-base workflow onto another product or add steps solely to match a template. Choose a sensible default path and put optional alternatives or troubleshooting after the main walkthrough.

For each substantive step, include:

- **Action:** concrete instructions for the presenter, with required inputs.
- **Prompt:** a self-contained, copy-ready block when an assistant is involved.
- **Expected result:** what should be produced and the evidence-supported content to look for.
- **Check:** a quick way to verify success before continuing.

Add brief **Presenter says** lines only when they improve the live delivery. Clearly distinguish "say this" from "paste this."

Make data pointers usable: link to verified archives, source folders, guides, and relevant records. Use full absolute local paths for the current host and verified URLs for remote resources. Explain which local inputs must be uploaded for an assistant that cannot read local files. For reusable or portable copies, use clearly named input placeholders rather than implying another machine can open this host's paths.

Provide filenames, required formats, scope, and destination placeholders for outputs when relevant. Reuse an existing named resource rather than creating a duplicate unless the user requests a fresh one. Never assume that uploading a ZIP extracts or reads its contents.

## 4. Write useful tests, not scripted success

- Include the user's requested examples; do not invent an arbitrary number of tests.
- Make each prompt independently understandable: identify the resource, task, audience, source cutoff when relevant, output format, and citation or evidence expectations.
- Keep source-grounded **facts to check** separate from **suggested analysis**, proposed actions, invented meeting details, or presenter assumptions.
- Expected results should identify meaningful invariants, not demand a word-for-word response or unjustified ranking. Cite the source records behind material expected facts.
- Include at least the relevant failure checks: stale issues, double-counted amounts, scope confusion, unsupported predictions, or missing output files. Select those that actually apply.
- If the demo requests an HTML/PDF/workbook artifact, check that a real file is produced and can be opened; a description or unexecuted code block is not the same output.
- Do not run the demonstrated workflow, publish, message customers, schedule meetings, or change permissions just because the runbook contains those instructions. Generating a script is not authorization to execute it.

## 5. Produce both deliverables

Write the complete runbook in Markdown first, using numbered stages, clear headings, readable tables, and fenced prompt blocks. Keep source setup and knowledge-base creation prompts as short as the user requests; a detailed runbook does not justify expanding an approved short prompt.

Render the PDF from that exact Markdown, not from a separately summarized draft. Both files must contain the same steps, prompts, data references, expected results, and caveats in the same order. Only presentation may differ. Do not place the PDF in a separate archive or deliver a placeholder instead.

For text-and-table runbooks, use the bundled helper:

```text
<python> <skill-folder>/scripts/render_runbook.py <markdown-file> <pdf-file>
```

The helper requires ReportLab. Prefer the environment's bundled Python and dependencies. It supports the ordinary Markdown used in runbooks, including headings, lists, tables, links, blockquotes, and fenced prompts. It is not a general image/diagram renderer; use another available document renderer when those features are required. Follow any applicable PDF-authoring instructions.

Render PDF pages to images with an available PDF renderer and visually inspect every page, including long prompts, tables, page breaks, and link text. Extract text as an additional content-preservation check, not as a substitute for layout inspection. Keep prompt wording, placeholders, amounts, and source dates intact.

Store previews and working files outside final deliverables. If one format or PDF verification fails, report the incomplete result rather than claiming both files are ready.

## Completion check

- The walkthrough is linear, executable by a presenter, and does not depend on unexplained conversational references.
- Raw-data pointers and relevant source evidence are verified, or access gaps are clearly stated.
- User-requested steps and sample prompts are present, including the latest corrections and exclusions.
- Expected results are grounded, dated where needed, and distinguish facts from recommendations.
- Both Markdown and PDF exist, preserve the same content, and the PDF passed visual review.
- Return links to **exactly the two runbook deliverables**, with a brief description. Do not include helper scripts, screenshots, manifests, extra archives, or generated demo outputs unless the user asks for them.
