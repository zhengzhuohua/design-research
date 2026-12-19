---
name: design-research
description: A model-independent protocol for researching an architecture project from brief and constraints through design development, construction, and post-occupancy evidence, then producing a visual HTML dossier that separates sourced evidence from critical commentary and human design decisions. Use for project pages, case studies, design-method analysis, and architectural theory; not for simple architecture trivia or one-off image searches.
metadata:
  version: "0.4.11"
  short-description: Model-independent, evidence-based HTML dossiers for learning architectural design
  image-storage: "remote"
---

# Design Research

This is a model-independent research protocol. If the host supports skills, invoke it as `$design-research`; otherwise provide this file and the referenced policies to any AI model as the task contract. The model may research, organize, compare, and propose design questions, but it must not silently make the final design decision for a person.

The default deliverable is a single project HTML page with sourced visual evidence and a relative link back to a resource directory. A completed project page is a test case, never the structural template. The dossier has two layers that must stay visibly separate:

- the **evidence layer** records what the public record supports;
- the **commentary layer** states what a named critic, theorist, or this dossier thinks the evidence means and what a designer might test next.

Read [references/critical-commentary-policy.md](references/critical-commentary-policy.md) before writing commentary. A commentary claim is never allowed to masquerade as a fact, a quotation, or the original team's undocumented process.

## Operating Contract for Any AI

Use the following state machine and stop conditions rather than improvising a plausible design story:

1. **skeleton** — identify the project, scope, sources, and known gaps; placeholders are not findings.
2. **in-research** — collect and classify sources, images, dates, voices, and competing figures.
3. **evidence-reviewed** — every strong claim points to a numbered source and is labelled `Confirmed`, `Reported`, `Estimated / target`, or `Not verified`.
4. **decision-ready** — only after a person reviews the evidence, trade-offs, externalities, and missing information; this means ready for human deliberation, not approved for construction.

Stop or return an evidence-gap register when the source record does not support a process claim, when a page is inaccessible and no legitimate cross-check exists, or when the model would have to infer a dimension, standard, quotation, contractor, calculation, or design sequence. Do not fill the gap with a likely detail. If the model cannot write to the requested directory, return complete content or a patch plus the intended file paths instead of claiming that files were created.

Do not mark a page `evidence-reviewed` until the firm-signature evidence completeness audit has been recorded with the official media inventory, the firm/project-type checklist, the search paths, and the remaining gaps. A photo-only page is not evidence-reviewed merely because its captions are complete.

The human decision gate remains mandatory. The AI must expose options, evidence, costs, risks, disconfirming conditions, and unresolved questions. The person responsible for the project decides what is appropriate after checking codes, structure, budget, procurement, operation, accessibility, ethics, and site conditions.

## Outcome

Produce four verifiable result groups:

1. **Project dossier** — a project HTML page following the `00–11` research sequence, with critical reading and evidence-backed teaching cards (up to six; fewer are correct when the evidence does not support more).
2. **Evidence register** — a numbered source ledger plus an uncertainty/evidence-gap register and the firm-signature coverage ledger that record language, dates, access method, competing figures, expected artifact classes, search paths, and claim status.
3. **Traceable visual record** — drawings, photographs, captions, credits, and source links using remote official/public image URLs by default; a page may opt into `local-assets` mode when the user chooses to save those images under `assets/<project-slug>/`.
4. **Human-review brief** — cited commentary and candidate actions with trade-offs, falsification conditions, unresolved risks, and validation results for links, images, anchors, required sections, status, and placeholders. The brief is for human deliberation, not an AI approval.

## Core Research Sequence

Organize the page around **six evidence questions plus one interpretive position layer**:

1. **Problem** — What did the client or city need to change?
2. **Constraints** — Which site, technical, regulatory, social, and operational conditions shaped the project?
3. **Form** — What is documented about the project's concept, form, public space, and design decisions? Report the record; do not invent a missing design process.
4. **Systems** — How were structure, envelope, landscape, services, safety, and specialist programs integrated?
5. **Delivery** — How did drawings, coordination, procurement, and construction make the concept buildable?
6. **Performance** — What do operation, users, maintenance, economics, and criticism show after completion?
7. **Position** — What design philosophy or theoretical tradition does this project exemplify, extend, or argue against (e.g. phenomenology, critical regionalism, typology, functionalism, parametricism, post-critical practice)? Which named critics, theorists, or rival projects does it agree or disagree with, and on what specific evidence?

Then extract transferable design lessons as teaching material, not as a verdict and not as a claim about the original team's undocumented procedure. Each lesson should pose a question or exercise that a reader can use to interrogate their own project and should state what evidence would make the lesson fail.

Read [references/research-framework.md](references/research-framework.md) for the detailed matrix and method-extraction procedure.

## Evidence Rules

Apply [references/evidence-policy.md](references/evidence-policy.md) whenever claims are externally sourced.

- Prefer primary sources: owner, architect, engineer, operator, authority, original-language material.
- Use professional media for process, interviews, criticism, and construction detail; use encyclopedias only as indexes.
- Record source language and publication/version date. If undated, say so and record the access date.
- Distinguish an original brief from a reconstructed brief, a design proposal from an as-built system, and a target from measured performance.
- Reconcile conflicting figures in a dedicated data-notes section; do not silently choose one.
- Write “未核实” / “not verified” when the required primary evidence is unavailable.
- Never invent drawings, quotations, technical standards, contractors, dimensions, or construction-document details.
- When a source is bot-protected, rate-limited, or paywalled, follow the retrieval ladder in [references/evidence-policy.md](references/evidence-policy.md) (“Retrieval and Access”) — browser UA, Wayback/CDX, authorised republication, independent cross-check, browser rendering — record the access method in the ledger, and keep the original URL in the source list for readers: a scraper block does not mean the page is unreadable by a person.

## Evidence Before Narrative

A plausible design story is not evidence. Apply these rules whenever a section would explain how the project came into being:

- Require a dated or attributable record for every process claim: sketch, massing diagram, physical or digital model study, competition board, drawing revision, presentation, or a statement by a named participant.
- Separate three voices: **(a) stated intent** — what the architect, client, or engineer says they sought; **(b) documented outcome** — what drawings, photographs, specifications, or post-occupancy evidence show; **(c) analyst synthesis** — relationships a researcher infers across the record. Label each; never turn (b) or (c) into (a).
- When public sources contain no step-by-step design record, say so under the relevant topic and **omit the process narrative**. Never reverse-engineer finished geometry into numbered “first, then, finally” moves, and never present those moves as what the designers did.
- Do not use an “editorial interpretation” label to authorize speculation. An editorial diagram is permitted only for a relationship that is already stated in sources or directly verifiable, such as a dated timeline, a documented organisation, or a measured comparison. It must not simulate missing sketches, massing steps, form-generation logic, or calculation workflow.
- Missing process evidence does not remove section `03` from the dossier. Replace the unavailable chronology with other sourced subjects: explicit concept statements, programme and circulation organisation, public-space structure, landscape relationship, documented design constraints and material choices, competition or selection history, or built spatial experience tied to official imagery. **When a massing/process diagram is unavailable, still cover the envelope/façade system as its own documented concept** — what the skin is made of, how its pattern or module was generated (parametric logic, a named geometric or cultural reference, a performance driver such as shading/structure/views), and what sourced images show about it. This is a required fallback subject, not one optional item among many: an envelope has a documented rationale far more often than a massing sequence does, and dropping it leaves section `03` thin even when other substitute subjects are covered.
- Add a transferable-method synthesis only as the analyst's extraction across evidence. Phrase it as a design question or tested lesson for future projects, not as a claim about the original team's internal method.

## Critical & Philosophical Commentary

Apply [references/critical-commentary-policy.md](references/critical-commentary-policy.md) whenever a section interprets, judges, or teaches from the evidence rather than reporting it.

- Commentary may disagree with the architect's own account of the work — disagreement is the point of criticism — but it must cite the specific evidence it is reading against.
- Name the theoretical position explicitly (critical regionalism, phenomenology, typological urbanism, high-tech expressionism, etc.) instead of vague praise or blame ("elegant," "iconic," "contextual" used without definition).
- When critics disagree about the same project, present both readings with their evidence rather than silently picking a winner.
- Commentary is signed as the dossier's own voice ("this dossier reads X as…"), never ventriloquized as the architect's or a cited critic's words unless it is a direct, attributed quotation.
- A design lesson extracted from commentary must be falsifiable against the case: state what evidence would have made the lesson wrong.

Read [references/design-theory-glossary.md](references/design-theory-glossary.md) for working definitions of theoretical positions and reference voices to cite.

## Visual Evidence

Architecture project pages must show drawings and built evidence, not only explanatory prose.

- Prefer official project galleries for concept diagrams, sections, plans, and construction photos.
- Before accepting a photo-only record, run the firm-signature evidence completeness audit in [references/firm-evidence-completeness.md](references/firm-evidence-completeness.md). Enumerate the full official media gallery or embedded project data rather than only the first visible image or carousel slide; check the artifact types the firm, project type, client, and collaborators are known to publish, and record the search path for any expected artifact that is missing.
- Default to `data-image-storage="remote"` on the page body. In remote mode, every project-page image must use a direct, traceable `http(s)://` URL from an official or public source (`<img src="https://...">`); do not download images into `assets/<project-slug>/` or embed image binaries in the page. If a source is unstable, choose another traceable official/public URL or record the visual-evidence gap.
- A page may opt into `data-image-storage="local-assets"` when the user chooses local storage. In that mode, download the verified remote images into `assets/<project-slug>/`, reference those local files from the page, and keep the original source URL, caption, and copyright/credit note for every image. Never mix modes silently: the page tag is the source of truth.
- Place at least one image near every major claim it illustrates, not only in the hero, so the reader builds a visual counterpart to the text as they read instead of hunting a separate gallery afterward.
- Keep each image with its source page, caption, and copyright/credit note. Existing pages with local image copies must either declare `data-image-storage="local-assets"` or be migrated to verified remote URLs; remove the local copies only after the replacement links are checked.
- Use original sketches, process diagrams, sections, and plans only when the project team has genuinely published them. Preserve their original order and attribution; never use a redraw in their place.
- If the original process material does not exist publicly, show official built photographs or other verified evidence and describe only what they document. Do not fabricate a diagram sequence to make the page look methodologically complete.
- Do not use unsourced images, remove watermarks, or imply authorship of third-party drawings.

Read [references/html-blueprint.md](references/html-blueprint.md) for page structure, components, and image placement.

## Editable Sources and User Additions

Every dossier must let the reader extend its source list without editing code. Inside `11 Sources`, include the progressive-enhancement add-on from [assets/sources-addon.html](assets/sources-addon.html):

- keep the numbered `<ol class="sources">` evidence ledger untouched — it carries inline citations;
- render a separate “补充链接” list below it for arbitrary user-added links (articles, drawings, video, interviews, databases);
- require only a URL; title and note are optional, and the title falls back to the hostname;
- persist additions in `localStorage` under `dr-sources:<data-page-id>`, where `data-page-id` is the page filename or a stable generated id;
- let users delete individual additions and copy the whole list as Markdown;
- never send added links to a server, and never let the enhancement block reading or printing when JavaScript is unavailable.

User-added links are leads, not verified evidence. Do not treat them as numbered citations or as proof of a claim until they have been reviewed under the evidence rules.

## Directory Integration

When the project belongs to a resource directory, or when the user supplies only a link, a paragraph, or a name, support this flow:

1. Accept free-form input: a project URL, a firm URL, pasted article text, or a plain firm name.
2. Infer the firm and project from the official domain, known firm names, URL slug, or text patterns. Label the result as a guess and let the user correct it before writing anything.
3. Check for duplicates before writing. Canonicalize project URLs (scheme, hostname, default port, trailing slash, fragment, and query order) and project names (case, whitespace, and punctuation); ignore placeholder names such as “待补充项目”. Compare against both static directory entries and locally added records. If a static card stores only a local page path, retain or derive an official-URL alias so the official project URL still matches even when the user edits the display title. On a duplicate, do not append or create a firm section; report the existing firm and project location.
4. Match the firm by normalized name, known aliases/domains, and official website hostname, not by name alone. If a firm already exists, append the project to that existing static or dynamic section and preserve its current metadata. Keep projects linked to static firms in a separate local record from genuinely new firms. Only create a new firm section when both the project and the firm are new.
5. Create the project card directly in the directory, not only a “to-do” note, and generate a downloadable project-page skeleton with sections `00–11`, the supplied link pre-filled as `src-1` in `11 Sources`, plus the editable-sources add-on.
6. Mark generated pages clearly as “待研究 / research skeleton” and set their status to `skeleton`. Never present placeholder sections as finished research; use this protocol to replace every “待补充” with sourced content.
7. Persist directory additions locally and update counts and table-of-contents entries without double-counting static, linked, and dynamic records. When the user asks for full research, replace the skeleton in `projects/` and relink the directory card to the finished page.
8. If the host AI cannot write files, return the generated page content or a patch for the person to save; never claim that a download or file update happened when it did not.

## Production Workflow

1. **Define the project and output path.** Confirm the project title, firm, location, year, project type, output folder, current research status, and whether the page belongs to an existing directory.
2. **Collect sources before drafting.** Build a source ledger, run the firm-signature evidence completeness audit in [references/firm-evidence-completeness.md](references/firm-evidence-completeness.md), enumerate all official project media (including diagrams, models, plans, sections, and hidden carousel slides), and identify missing evidence, access restrictions, and conflicting versions.
3. **Map documented decisions and evidence gaps.** Before writing section `03`, output the firm-signature coverage ledger required by [references/firm-evidence-completeness.md](references/firm-evidence-completeness.md): list expected artifact classes, every official media item found, the search path for each missing class, and the resulting gap. Then draft the six-question matrix; mark each claimed link as stated intent, documented outcome, or analyst inference, and list process stages that no public source records.
4. **Select visual evidence.** Gather official diagrams, models, sections, plans, and photographs only where they exist, following the completeness audit rather than a photo-first selection habit. Use traceable remote official/public URLs by default and do not create a local image asset folder. Only when the user selects `--image-storage local-assets` / `data-image-storage="local-assets"`, download the verified images into `assets/<project-slug>/` and reference the local copies. If a source is unstable, replace it with another verified remote source or record the missing evidence. If only built imagery exists after the audit, select it without inventing missing process drawings.
5. **Scaffold from the canonical structure.** Use [assets/project-template.html](assets/project-template.html) or run `scripts/new_project.py`; the case-independent section contract is [references/dossier-architecture.md](references/dossier-architecture.md). Do not open another project's finished HTML to recover layout or structure. If a reusable block is missing, add it to the template and blueprint first, then use it here.
6. **Write and fill the page.** Keep the research sequence, cite claims, replace every placeholder with project-specific evidence, and preserve an explicit status until a person has reviewed the page.
7. **Add critical reading and teaching material.** Name the theoretical position, distinguish cited voices from this dossier's reading, and write up to six evidence-backed teaching cards with self-check and falsification conditions. Do not pad the set or attribute analyst synthesis to the original team.
8. **Prepare the human decision brief.** For each candidate design action, state supporting evidence, benefits, costs, risks, disconfirming evidence, and the question the responsible person must decide.
9. **Validate.** Run `scripts/validate_project_page.py <page.html>` and fix all failures; report remaining evidence gaps rather than hiding them.
10. **Add editable sources.** Copy the add-on from `assets/sources-addon.html` into `11 Sources` and set a stable `data-page-id`.
11. **Record reusable improvements.** If a new case exposes a gap in the framework or template, update the skill generally rather than hard-coding that project.

## Scripts

- `scripts/new_project.py` — create a project HTML page and asset folder from the template.
- `scripts/validate_project_page.py` — validate required sections, anchors, local links, image captions, source list, and placeholders.
- `scripts/validate_skill.py` — validate the skill package itself.

Run scripts from the skill root or pass paths explicitly. The scripts use only the Python standard library.

## Page Requirements

The default page must include:

- `00` research framework;
- `01` project position;
- `02` brief and constraints;
- `03` concept, form, and public space as documented — original process diagrams where public, otherwise attributable concept statements plus verified built/spatial evidence; never a fabricated massing sequence;
- `04` design development and system integration;
- `05` delivery, procurement, and construction;
- `06` operation and post-occupancy evidence;
- `07` critical and philosophical reading — named theoretical position(s), cited critics/theorists where they exist, disputed readings presented side by side, every claim pointing at a specific evidence item;
- `08` design lessons — up to six falsifiable teaching cards when evidence supports them (principle, evidence, self-check question, falsification condition, counter-example where available), not a generic process summary;
- `09` actors and organization;
- `10` data discrepancies and definitions;
- `11` sources and unverified items, including the editable “补充链接” add-on.

If the page is part of a directory, preserve the directory return link and previous/next navigation. If the project has no public evidence for a stage, keep the section and state the evidence gap; do not delete the stage from the research structure. Keeping a section does not require filling every subsection: delete any massing-generation or process block that lacked source evidence and replace it with another documented subject relevant to that section. A page may remain `skeleton`, `in-research`, or `evidence-reviewed`; do not label it `decision-ready` until a person has reviewed the evidence and the decision brief.

## Iteration Rule

Treat this skill as a versioned research product. Improve it only from demonstrated use:

- add a rule when a real project reveals a repeated failure;
- add a reference or script when it reduces repeated work;
- update `metadata.version` in `SKILL.md` and `CHANGELOG.md`;
- run both validators;
- commit the change to the private repository until the workflow is mature enough to publish.
