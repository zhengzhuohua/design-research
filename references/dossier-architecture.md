# Canonical Dossier Architecture

This is the skill's own page contract. It is derived from the research method, not from any one building. Never read a finished project page to discover layout or section order; scaffold from `assets/project-template.html`, which implements this contract. Existing dossiers are regression tests only.

## 1. Non-negotiable reading sequence

The page must work as one continuous research argument:

`00 method → 01 position → 02 brief/constraints → 03 form → 04 systems → 05 delivery → 06 performance → 07 critical & philosophical reading → 08 design lessons → 09 actors → 10 data notes → 11 sources`

Keep all twelve sections even when public evidence is thin. A named evidence gap is a finding; a deleted stage is a hole in the method. Keep the section, not every possible subsection: when no source records a design step, drop that claimed step rather than filling it with reconstruction.

## 2. Page shell

In order:

1. Top bar with return link to the parent directory and a contextual crumb.
2. Hero: eyebrow (firm + dossier label), project title with original-language title first, location/dates/type line, one-sentence research thesis framed as a problem, 4–6 metric cards, evidence-boundary note, lead image with source caption.
3. Main + sticky side column. Side column: numbered table of contents, project fact card, one-line usage note.
4. Previous / back / next pager.
5. Footer with research date and a compact evidence-policy reminder.

The page is self-contained: inline CSS, no required JavaScript for reading, responsive single-column collapse, dark-mode support, print rules, local relative images. Optional enhancements must degrade gracefully.

## 3. Section contract

| Section | Anchor id | Purpose | Required components | Evidence gate / common failure |
|---|---|---|---|---|
| 00 Method | `method` | Tell the reader how to study the project before giving conclusions. | Six research-question cards; three optional reading paths anchored to real sections. | Fails when it is a generic essay or repeats the executive summary. Questions must be project-specific. |
| 01 Position | `overview` | Define the real problem and the project's answer. | One-paragraph thesis; 2–4 evidenced tension points; one context image or quote. | Fails when it opens with architect biography or marketing adjectives. |
| 02 Brief | `brief` | Separate the given task from conditions reconstructed by research. | Confirmed goals; reconstructed site/technical/social/economic conditions; explicit statement of which original documents are unavailable. | Fails when reconstructed goals are presented as an original client brief. |
| 03 Concept | `concept` | Report documented concept, form, section, circulation and public-space decisions; separate stated intent from built outcome. | If public: original, attributed process/massing diagrams in their real order. If absent: named evidence gap plus other sourced subjects — explicit design statements, programme/circulation/spatial organisation, site–landscape relationship, material or structural choices, selection history, and official built imagery. Each visual tied to a verified fact. | Fails when an analyst fabricates a “first–then–finally” massing sequence, redraws missing steps, or treats built features as proof of design chronology. A labelled editorial diagram does not cure unsupported content. |
| 04 Development | `development` | Show how form became coordinated, buildable systems. | Section/plan or construction image; system cards or sub-sections for structure, envelope, landscape, services, safety/specialist programs; one evidence photo per major claim. | Fails when it is a materials list. State requirement → design response → trade-off → maintenance/coordination consequence. |
| 05 Delivery | `delivery` | Trace procurement, coordination, construction and hand-over. | Dated timeline; procurement/protocol evidence; construction photographs; schedule/cost disputes; missing-drawing note. | Fails when target dates are reported as outcomes or renderings are used as construction proof. |
| 06 Performance | `performance` | Compare promises with post-occupancy evidence. | Facts verified after opening/use; positive evidence; tensions/criticism; image of occupation; explicit “not yet measurable” list. | Fails when awards replace measured performance or a controversy is omitted. Separate designed capacity, target and measured result. |
| 07 Critical reading | `critical-reading` | Name the theoretical position(s) the project exemplifies or argues against; present disputed critical readings with their evidence. | A theory-dialogue panel where a real dispute exists, or a single sourced reading where it does not; every evaluative claim cites the evidence it is read against; cited critics distinguished from the dossier's own voice. | Fails when a position is named without evidence, when a fake debate is manufactured, or when the dossier's own opinion is phrased as uncontested fact. See `critical-commentary-policy.md`. |
| 08 Design lessons | `design-lessons` | Extract transferable, falsifiable design lessons from the case as analyst synthesis. | Six teaching cards: imperative principle + evidence + self-check question + falsification condition + counter-example where one exists; state that these are research extraction, not the original team's method. | Fails when it is a verdict or slogan, when inference is attributed to the makers, when a card cannot fail, or when a lesson cannot be traced to case evidence. |
| 09 Actors | `actors` | Show the project as a coordinated organisation. | Role/organisation table or diagram covering client, design architect, executive architect, engineers, consultants, fabricators, contractor, operator, users/funders. | Fails when credit is reduced to one designer; distinguish responsibility from authorship and note unverified roles. |
| 10 Data notes | `data-notes` | Reconcile conflicting figures and definitions. | Comparison table (indicator, source A, source B, handling/reason); common-misreading callouts. | Fails when conflicting numbers are silently averaged or one source is chosen by convenience. |
| 11 Sources | `sources` | Make every claim auditable and open to extension. | Numbered `<ol class="sources">` ledger with `src-N` ids, title links, language, date/version, access date, supported claims; unverified items; the editable “补充链接” add-on with stable `data-page-id`. | Fails when bibliography is decorative, citations are broken, language/date is missing, or user-added leads are mixed into verified evidence. |

## 4. Hero metrics and units

- Use 4–6 metrics a reader will remember; each is a number/date plus its definition and source qualifier.
- Keep original units alongside converted units when conversion may round differently.
- If respected sources disagree, show the discrepancy in the metric note and expand in `10 Data notes`.
- Never let a metric card carry a claim that no source in `11 Sources` supports.

## 5. Evidence before narrative

- A claim that `A led to B`, `the volume was first lifted and then opened`, or `the team used X to generate Y` is a process claim. It needs a dated sketch, diagram, model, drawing revision, presentation, or a statement attributable to a named participant.
- Distinguish **stated intent** (what makers say they wanted), **documented outcome** (what built imagery, documents, and measurements show), and **analyst synthesis** (a transferable lesson or cross-case inference). Never promote the second or third into the first.
- If public material contains no design-development record, write “在本页查阅的公开资料中未见……” / “not found in the public record reviewed” and move to another documented subject. Do not reverse-engineer a chronology from the finished building.
- An editorial diagram may clarify only a relation already explicit in evidence: time (dated timeline), quantity (measured comparison), organisation (contractual roles), or a stated design concept. It may not stand in for missing sketches, form-generation steps, or engineering iterations.
- Section `03` may therefore be thematic rather than chronological. Legitimate substitutes include concept statements, programme organisation, circulation and public-space structure, site/landscape relationship, material and structural expression, and documented constraints. Missing process evidence is recorded in `10`/`11` as unverified, not solved by illustration.

## 6. Visual evidence grammar

- **Hero image** establishes position and research question.
- **Context image** locates site/city/landscape in `01–02`.
- **Process sequence** in `03` appears only when original process artifacts are public. Preserve their order and attribution. If they are not public, omit the sequence and use attributable concept statements with built/spatial evidence. Never draw a surrogate sequence merely because the template offers a diagram grid.
- **Technical evidence** in `04`: official drawings/sections preferred; construction photography may prove a system existed and how it was assembled, but not structural calculations.
- **Delivery photographs** in `05` document construction state; captions describe only what is visibly verifiable.
- **Post-occupancy photographs** in `06` document use, access, material condition or public life. A glossy hero rendering is not post-occupancy evidence.
- Every image sits in a `<figure>` with non-empty `alt` and `<figcaption>` stating what it shows, its date/phase where known, credit/copyright, and source link. The page body declares `data-image-storage="remote"` by default and uses traceable remote `http(s)://` official/public URLs. Only when the user selects `data-image-storage="local-assets"` may verified images be stored under `assets/<project-slug>/`; the original source link and credit must still be retained.

## 7. Citation and claim discipline

- Inline citations use numbered superscript links to `#src-N`, never bare “according to reports”.
- The numbered ledger is curated evidence. The editable add-on is a separate reader-owned leads list and never becomes proof automatically.
- Each key claim records source language and publication/version date. Chinese sources used only as leads or terminology references must say so under the project's source-policy rules.
- Distinguish four voices in `06`: operator/owner statements, user/visitor evidence, independent criticism, and legal/labour disputes. Label opinion as opinion.

## 8. Writing shape and density

- Lead with the problem, then evidence, then consequence.
- Use short sections with informative subheads; paragraphs should usually carry one claim and at least one citation.
- Use tables for comparison/timelines for chronology/cards for parallel categories; avoid turning everything into oversized cards.
- Design-lesson teaching cards (`08`) should each begin with an imperative design action, point at the evidence behind it, and end with a falsification condition and, where possible, a counter-example. Introduce the set as the researcher's evidence-based extraction, not as a reconstruction of the makers' internal procedure. Critical-reading claims (`07`) must each cite the specific evidence they are read against; see `critical-commentary-policy.md`.
- Keep the page useful to two readers: a designer looking for transferable method and a researcher checking evidence.

## 9. Minimum QA gates

1. All required anchors exist and table-of-contents/reading-path/pager links resolve.
2. At least three locally stored, sourced images with captions and `alt`; ideally one visual for every major stage.
3. No unresolved template tokens, task markers, empty figure slots or broken local links.
4. Every metric and strong claim maps to a numbered source; conflicting figures appear in `10 Data notes`.
5. Unverifiable brief/calculation/cost/performance items are explicitly labelled “未核实” with the missing document named.
6. Editable sources add-on exists inside `11 Sources`, has stable `data-page-id`, and does not change the numbered ledger.
7. Desktop and narrow-width rendering checked for overflow and readable tables.
8. Every design-process or massing-generation statement traces to an original record or named statement. Unsupported sequences and editorial stand-ins have been removed, not merely relabelled.
9. Any transferable method is visibly framed as analyst synthesis and does not attribute inferred intentions or steps to the original team.
10. Every evaluative claim in `07 Critical reading` cites the evidence it is read against, and cited critics are distinguished from the dossier's own voice.
11. Every teaching card in `08 Design lessons` states a falsification condition; a card with none is reworked until it has one.
