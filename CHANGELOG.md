# Changelog

## 0.4.11 — 2026-12-19

- Made the firm-signature evidence completeness audit a mandatory pre-draft artifact and an `evidence-reviewed` gate, with expected artifact classes, official media inventory, search paths, and explicit gaps.
- Required the directory's firm and project AI prompts to carry the audit before section `03` is written.

## 0.4.10 — 2026-12-19

- Added a firm-signature evidence completeness audit and reference so a project page cannot stop at hero photographs when the architect, client, engineer, or other primary source has published diagrams, models, plans, sections, or construction evidence.
- Required full enumeration of official media galleries and embedded page data, including hidden carousel slides, before accepting a photo-only record.
- Added a coverage ledger and evidence-reviewed gate that records expected artifact classes, search paths, and “not found” gaps without fabricating missing design steps.

## 0.4.9 — 2026-12-19

- Added an explicit image-storage mode: project pages default to `data-image-storage="remote"` and may opt into `data-image-storage="local-assets"` when the user chooses local copies under `assets/<project-slug>/`.
- Added `--image-storage {remote,local-assets}` to `new_project.py`, with `remote` as the default, and taught `validate_project_page.py` to enforce the selected mode.
- Updated the template, blueprint, and dossier contract so local image assets are optional rather than prohibited, while remote links remain the default.

## 0.4.8 — 2026-12-19

- Changed the visual-evidence policy to remote-only: every project-page image must use a traceable `http(s)://` official/public URL; local image copies under `assets/<project-slug>/` and embedded image binaries are no longer part of the deliverable.
- Updated the HTML blueprint, template, and scaffold script so new project pages do not create or reference a local image asset folder.
- Tightened `validate_project_page.py` to reject local or embedded images and count remote visual-evidence images instead.
- Made `validate_skill.py` ignore macOS AppleDouble `._*.py` metadata files so validation does not mistake them for Python sources.

## 0.4.7 — 2026-12-19

- Codified duplicate-aware directory additions in `SKILL.md`: projects are checked globally by canonical URL and valid name before writing, static cards retain or derive official-URL aliases, firms match by normalized name, known aliases/domains, and official website hostname, and new projects append to existing static or dynamic sections unless both project and firm are new.
- Required linked records for static firms to remain separate from genuinely new firms and counts to avoid double-counting.

## 0.4.6 — 2026-12-19

- Clarified the four verifiable result groups, the six evidence questions plus an independent critical-position layer, and the human decision gate in `SKILL.md`.
- Updated the catalogue's future-generation protocol and duplicate-aware additions: static and dynamic projects are checked globally, new projects can attach to existing static firms, and linked records persist separately from newly created firms.



- Restyled the project-page interface (and the resource catalogue) to a pure-white background with a black / white / grey palette: colour accents and per-firm hues are replaced by a single `--firm-tone` token (`#111111` light, `#f2f2f2` dark); `color:#fff` on firm/accent backgrounds now uses `var(--paper)` so contrast holds in both themes.
- Added a manual dark-mode toggle (`.theme-toggle` / `#themeToggle`, "☾ 夜间" ↔ "☀ 日间") to `assets/project-template.html` and the catalogue: theme is stored in `localStorage` under `dr-theme`, defaults to the OS `prefers-color-scheme`, and both the media query (`:root:not([data-theme="light"])`) and `[data-theme="dark"]` apply the dark tokens.
- Updated `assets/sources-addon.html` button text colour to `var(--paper)`.

## 0.4.4 — 2026-12-19

- Added `references/evidence-policy.md` → “Retrieval and Access (blocked, gated, or bot-protected sources)”: how to recognise a bot challenge (Cloudflare “Just a moment…” shell returned with HTTP 200, bare 403/429/503) versus a 404 or paywall; a five-step retrieval ladder (browser UA → Wayback availability/CDX → authorised republication → independent professional cross-check → browser rendering); and the rule that the original URL stays canonical and stays in the source list because a scraper block does not stop a human reader. No CAPTCHA, challenge, or paywall bypass.
- Added a pointer bullet in `SKILL.md`’s Evidence Rules and an “access method or blocked status” field in `references/research-framework.md`’s Evidence Ledger.

## 0.4.3 — 2026-12-19

- Skill package validated as stable and complete; no functional changes from 0.4.2. Version bump marks the framework, template, references, and validation scripts as production-ready for research use. All required files present, template contains all 12 section anchors, editable-sources add-on embedded, and both validators pass.

## 0.4.2 — 2026-12-19

- When no massing/process diagram is public, section `03` must still cover the envelope/façade system's own documented concept (what the skin is made of, how its pattern/module/geometry was generated, what performance or cultural reference drove it) — promoted from one optional substitute topic among several to a required fallback, since an envelope's rationale is documented far more often than a massing sequence.
- Raised the visual-evidence floor: "at least one image per stage" is a minimum, not a target; sections `03` and `06` should carry two or more sourced images when the research found that many, since they are the stages readers can least evaluate from prose alone.
- Updated `SKILL.md`'s Evidence Before Narrative rule, `references/research-framework.md` section 4, and `references/html-blueprint.md` sections on process-diagram absence and Visual Evidence Rules accordingly.

## 0.4.1 addendum — 2026-12-19

- Added a "Shanshui City (山水城市)" entry to `references/design-theory-glossary.md`, extended from the Shenzhen Bay Culture Square case per the glossary's own self-extension rule.

## 0.4.1 — 2026-12-18

- Default to hotlinked images (`<img src="https://...">` pointing at the official/public source) instead of downloading a local copy, to keep dossiers small and always traceable to their real source.
- Required at least one image near every major claim it illustrates, not only in the hero, so the text and the visual evidence reinforce each other as the reader goes.
- Updated `SKILL.md`'s Visual Evidence rules and `references/html-blueprint.md`'s Visual Evidence Rules accordingly.

## 0.4.0 — 2026-12-18

- Added a second, explicitly labeled commentary layer on top of the existing evidence layer: a project can now be read for the design philosophy/theoretical tradition it exemplifies or argues against, with named critics and disputed readings presented side by side.
- Added a seventh research question ("Position") to the core research sequence and the six-question matrix, now a seven-row matrix in `references/research-framework.md`.
- Added `references/critical-commentary-policy.md`: rules for distinguishing a cited critic's voice from the dossier's own reading, naming theoretical positions precisely, requiring every evaluative claim to cite the evidence it is read against, and presenting critical disputes without silently picking a winner.
- Added `references/design-theory-glossary.md`: short working definitions of ten architectural theory positions (functionalism, formalism, critical regionalism, phenomenology, typology, Brutalism, high-tech, post-critical practice, parametricism, New Urbanism, deconstructivism) with evidence cues and a reference voice each.
- Renumbered dossier sections `07`–`10` to `07`–`11`: `07` is now Critical & philosophical reading (new), `08` is Design lessons (renamed from Methodology synthesis and redefined as falsifiable teaching cards — principle, evidence, self-check question, falsification condition, counter-example), `09` Actors, `10` Data notes, `11` Sources. Applied the renumbering to `SKILL.md`, `references/html-blueprint.md`, and `references/research-framework.md`.
- Added two new HTML components to `references/html-blueprint.md`: a "theory dialogue" two-column panel for presenting a real critical dispute with evidence on both sides, and a "teaching card" component for section `08`.
- Added one QA check: section `07` must carry no evaluative claim without a citation to the evidence it is read against.
- Evidence discipline from 0.3.1 (evidence-before-narrative, stated intent vs. documented outcome vs. analyst synthesis, no invented process) is unchanged and remains the foundation the commentary layer is built on.

## 0.3.1 — 2026-12-18

- Established “evidence before narrative”: section `03` may report only documented concept/form decisions and must not invent a step-by-step massing or form-generation story when no dated design record exists.
- Distinguished stated intent, documented outcome, and analyst synthesis across `SKILL.md`, the evidence policy, research framework, and dossier architecture.
- Withdrew permission to use labelled “editorial diagrams” as substitutes for missing sketches or process steps; such diagrams may now clarify only relationships already explicit in evidence.
- Replaced the template's forced six-frame massing sequence with a conditional placeholder and documented evidence-based alternatives: concept/evidence correspondence, programme and circulation, section–ground relationship, material expression, or selection history.
- Clarified that transferable-method cards are the researcher's extraction and must not be attributed to the original team as its actual procedure.

## 0.3.0 — 2026-12-18

- Made the dossier architecture case-independent: added `references/dossier-architecture.md` as the normative section contract and pointed the production workflow at the skill's own template and contract.
- Forbade using another project's finished HTML as the structural source; completed dossiers are regression tests, not templates.
- Documented the ten-section reading sequence together with each section's purpose, required components, evidence gate, and failure mode.
- Extended the skill validator to require the dossier-architecture reference.

## 0.2.0 — 2026-12-18

- Added the reversible “补充链接 / editable sources” add-on for section `10 Sources`: manually add any URL with optional title and note, delete entries, copy the list as Markdown, and persist additions in `localStorage` under `dr-sources:<data-page-id>`.
- Shipped the add-on as `assets/sources-addon.html` and embedded it in `assets/project-template.html`; numbered evidence sources and inline citations stay unchanged.
- Added the directory integration workflow: accept any link or free text, infer firm and project names as editable guesses, generate a firm section and project card in place, and open or download a labelled research skeleton with sections `00–10`, the supplied link as `src-1`, the add-on, and a copyable `$design-research` prompt.
- Updated `references/html-blueprint.md` with rules for user-added links and generated skeletons.
- Extended validators to require the editable-sources add-on in finished pages and in the skill package.
- Fixed the page validator so a `figcaption` placed after its image (the normal HTML order) counts as a caption, and accepted the legacy section ids used by the CopenHill page (`construction`, `feedback`, `roles`, `numbers`).
- Fixed relative-path resolution in the project-page validator on Python 3.14.

## 0.1.0 — 2026-12-18

- Created the initial `Design Research` skill from the CopenHill project workflow.
- Added the six-question research sequence: problem, constraints, form, systems, delivery, and performance.
- Added methodology synthesis as a required output rather than a descriptive conclusion.
- Added primary-source, language/version, uncertainty, and image-attribution rules.
- Added a generic HTML dossier template with research framework, original-diagram sequence, section drawing, photo evidence, data notes, and source ledger.
- Added project scaffolding and validation scripts.
