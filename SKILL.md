---
name: design-research
description: Research an architecture project from brief and constraints through design development, construction, and post-occupancy evidence, then produce a visual HTML dossier that pairs sourced evidence with critical and philosophical commentary so a reader learns how to design, not just what was built. Use for project pages, case studies, design-method analysis, and critical commentary on architectural theory; not for simple architecture trivia or one-off image searches.
metadata:
  version: "0.4.2"
  short-description: Evidence-based HTML dossiers with critical/philosophical commentary for learning architectural design
---

# Design Research

Create an evidence-based architecture project dossier that helps readers understand **what is documented about how the project was designed**, not merely what it looks like. The default deliverable is a single project HTML page with locally stored visual evidence and a relative link back to a resource directory.

The dossier architecture is defined by this skill itself. A completed project page is a test case, never the structural template.

A dossier has two layers that must stay visibly separate: an **evidence layer** (what is documented) and a **commentary layer** (what a critic or theorist would say it means, and what a designer should learn from it). The evidence layer answers "what happened." The commentary layer answers "why does this matter for how I design," and it is allowed to take a position — but every position must be labeled as commentary, never smuggled in as fact. Read [references/critical-commentary-policy.md](references/critical-commentary-policy.md) before writing any commentary.

## Outcome

Produce:

1. A project HTML page that follows the research sequence in this skill.
2. A local asset folder containing sourced diagrams and photographs.
3. A source list with language, version/date, and evidence role.
4. Critical and philosophical commentary that names a theoretical position and turns the case into falsifiable design-teaching cards, not only a methodology summary.
5. Validation results for links, images, anchors, required sections, and unresolved placeholders.

## Core Research Sequence

Organize the page around six questions:

1. **Problem** — What did the client or city need to change?
2. **Constraints** — Which site, technical, regulatory, social, and operational conditions shaped the project?
3. **Form** — What is documented about the project's concept, form, public space, and design decisions? Report the record; do not invent a missing design process.
4. **Systems** — How were structure, envelope, landscape, services, safety, and specialist programs integrated?
5. **Delivery** — How did drawings, coordination, procurement, and construction make the concept buildable?
6. **Performance** — What do operation, users, maintenance, economics, and criticism show after completion?
7. **Position** — What design philosophy or theoretical tradition does this project exemplify, extend, or argue against (e.g. phenomenology, critical regionalism, typology, functionalism, parametricism, post-critical practice)? Which named critics, theorists, or rival projects does it agree or disagree with, and on what specific evidence?

Then extract **transferable design lessons as teaching material** — not a verdict and not a trivia summary. Each lesson should pose a question or exercise a reader can use to interrogate their own project.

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
- Default to **hotlinking** images directly from their official/public source (`<img src="https://...">`) rather than downloading a local copy — this keeps the dossier small and always traceable to its real source. Only download and host a local copy when the user asks for one or the source is known to be unstable.
- Place at least one image near every major claim it illustrates, not only in the hero, so the reader builds a visual counterpart to the text as they read instead of hunting a separate gallery afterward.
- Keep each image with its source page, caption, and copyright/credit note.
- Use original sketches, process diagrams, sections, and plans only when the project team has genuinely published them. Preserve their original order and attribution; never use a redraw in their place.
- If the original process material does not exist publicly, show official built photographs or other verified evidence and describe only what they document. Do not fabricate a diagram sequence to make the page look methodologically complete.
- Do not use unsourced images, remove watermarks, or imply authorship of third-party drawings.

Read [references/html-blueprint.md](references/html-blueprint.md) for page structure, components, and image placement.

## Editable Sources and User Additions

Every dossier must let the reader extend its source list without editing code. Inside `10 Sources`, include the progressive-enhancement add-on from [assets/sources-addon.html](assets/sources-addon.html):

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
3. Create the firm section and a project card directly in the directory, not only a “to-do” note.
4. Generate a downloadable project-page skeleton with sections `00–10` and the supplied link pre-filled as `src-1` in `10 Sources`, plus the editable-sources add-on.
5. Mark generated pages clearly as “待研究 / research skeleton”. Never present placeholder sections as finished research; use `$design-research` to replace every “待补充” with sourced content.
6. Persist directory additions locally and update counts and table-of-contents entries. When the user asks for full research, replace the skeleton in `projects/` and relink the directory card to the finished page.

## Production Workflow

1. **Define the project and output path.** Confirm the project title, firm, location, year, project type, output folder, and whether the page belongs to an existing directory.
2. **Collect sources before drafting.** Build a source ledger and identify missing evidence.
3. **Map documented decisions and evidence gaps.** Draft the six-question matrix before writing; mark each claimed link as stated intent, documented outcome, or analyst inference, and list process stages that no public source records.
4. **Select visual evidence.** Gather official diagrams, sections, plans, and photographs only where they exist; save them under `assets/<project-slug>/`. If only built imagery exists, select it without inventing the missing process drawings.
5. **Scaffold from the canonical structure.** Use [assets/project-template.html](assets/project-template.html) or run `scripts/new_project.py`; the case-independent section contract is [references/dossier-architecture.md](references/dossier-architecture.md). Do not open another project's finished HTML to recover layout or structure. If a reusable block is missing, add it to the template and blueprint first, then use it here.
6. **Write and fill the page.** Keep the research sequence, cite claims, and replace every placeholder with project-specific evidence.
7. **Add methodology synthesis.** Extract six transferable actions with evidence and a new-project question.
8. **Validate.** Run `scripts/validate_project_page.py <page.html>` and fix all failures.
9. **Add editable sources.** Copy the add-on from `assets/sources-addon.html` into `10 Sources` and set a stable `data-page-id`.
10. **Record reusable improvements.** If a new case exposes a gap in the framework or template, update the skill generally rather than hard-coding that project.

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
- `08` design lessons — six falsifiable teaching cards (principle, evidence, self-check question, falsification condition, counter-example where available), not a plain methodology summary;
- `09` actors and organization;
- `10` data discrepancies and definitions;
- `11` sources and unverified items, including the editable “补充链接” add-on.

If the page is part of a directory, preserve the directory return link and previous/next navigation. If the project has no public evidence for a stage, keep the section and state the evidence gap; do not delete the stage from the research structure. Keeping a section does not require filling every subsection: delete any massing-generation or process block that lacked source evidence and replace it with another documented subject relevant to that section.

## Iteration Rule

Treat this skill as a versioned research product. Improve it only from demonstrated use:

- add a rule when a real project reveals a repeated failure;
- add a reference or script when it reduces repeated work;
- update `metadata.version` in `SKILL.md` and `CHANGELOG.md`;
- run both validators;
- commit the change to the private repository until the workflow is mature enough to publish.
