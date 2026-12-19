# HTML Dossier Blueprint

The HTML page is a research interface, not a brochure. It should let a reader scan the method, inspect visual evidence, and verify sources.

## 1. Page Shell

Use a single self-contained HTML file with inline CSS and no required JavaScript for reading. Optional JavaScript may progressively enhance the page (for example the editable-sources add-on). Preserve:

- responsive layout;
- light/dark color-scheme support;
- a sticky or top-of-page table of contents on wide screens;
- a return link to the parent resource directory;
- previous/next project navigation when used in a directory;
- print-friendly rules;
- `data-image-storage="remote"` by default, or `data-image-storage="local-assets"` when local image copies are explicitly selected.

Recommended file structure:

```text
projects/
|-- project-slug.html
`-- assets/                  # only for data-image-storage="local-assets"
    `-- project-slug/
        |-- diagram-01.jpg
        `-- photo-01.jpg
```

## 2. Required Sections

1. **Hero** — project name, location, dates, type, one-sentence research thesis, key metrics, evidence-boundary note, one lead image.
2. **00 Research framework** — six questions and optional reading paths.
3. **01 Project position** — problem/action/cost, project thesis.
4. **02 Brief and constraints** — confirmed goals, reconstructed brief, site/technical/social constraints, unknown documents.
5. **03 Concept and form** — original process/massing diagrams with captions only where the project team published them; otherwise a named evidence gap plus attributable concept statements and other documented form/space subjects. Never force a generation sequence.
6. **04 System integration** — section drawing, system cards, photos of structure/process/landscape/envelope.
7. **05 Delivery** — timeline, coordination/procurement/construction evidence, missing drawing-set note.
8. **06 Performance** — measured outcomes, positive evidence, tensions/criticism, visual evidence.
9. **07 Critical & philosophical reading** — named theoretical position(s), cited critics/theorists where they exist, disputed readings presented side by side, every claim pointing at a specific evidence item. See [critical-commentary-policy.md](critical-commentary-policy.md).
10. **08 Design lessons** — six falsifiable teaching cards (principle, evidence, self-check question, falsification condition, counter-example where available), not a plain methodology summary.
11. **09 Actors** — client, architect, engineers, landscape, contractors, specialist suppliers, users.
12. **10 Data notes** — discrepancies and definitions.
13. **11 Sources** — source list with language/date, unverified items, and the editable “补充链接” add-on.

If a section has no public evidence, keep it and state the gap.

## 3. Visual Evidence Rules

Each major research stage should include at least one of:

- original process/massing diagram;
- plan, section, or elevation;
- construction or fabrication photograph;
- operational or post-occupancy photograph;
- structured comparison table or timeline.

Treat "at least one" as a floor, not a target. Section `03` (Concept and form) and section `06` (Performance) are the most visually dependent stages — a reader cannot evaluate an envelope concept or a built/post-occupancy claim from prose alone. Aim for two or more sourced images in each of these two sections whenever the research turned up that many; a single hero image for the whole page is not enough visual evidence for a multi-claim dossier. When a stage genuinely has only one sourceable image, say so rather than padding with a repeat or an unrelated shot.

Do not let a long page become text-only. By default every image is a **remote image URL** (`<img src="https://...">`) pointing at an official/public source, e.g. the architect's own gallery, a professional media outlet, or a correctly credited Wikimedia Commons file; the page body declares `data-image-storage="remote"`. Do not download images into a local `assets/` folder or embed image binaries in remote mode. If the user selects `data-image-storage="local-assets"`, download the verified remote images into `assets/<project-slug>/`, reference those local files, and still keep the original source link and credit for each image. Never mix the two modes silently. If a source is unstable, find another traceable remote source or record the missing visual evidence. Place at least one image near every major claim it supports — not only in the hero — so a reader builds a mental image alongside the text instead of reading a wall of prose and checking a gallery separately afterward. Keep the caption/credit/source-link discipline for every image (see Evidence and Drawings rules in `evidence-policy.md`).

### Massing sequence — conditional, original artifacts only

Use the grid only when original sketches or process diagrams are public. Preserve their order. Each card should contain:

- image;
- step number and short title;
- one sentence explaining the design decision;
- source link.

If no such artifacts exist, do not populate the grid with redraws, invented steps, or an “editorial” surrogate. Remove the block and use one of the alternatives below.

### When process diagrams do not exist

Keep section `03` but change its organizing subject. Useful evidence-based replacements:

- **the envelope/façade system's own documented concept — cover this one whenever any source exists for it, not just when convenient.** What the skin is made of, how its pattern/module/geometry was generated (a parametric rule, a named geometric or cultural reference, a performance driver such as shading, structural action, or framed views), and what the sourced images show about it. A building's envelope concept is documented in official material far more often than its massing sequence is; treat it as the default anchor for section `03` when the massing sequence is missing, not as one option on a list to skip.
- a sourced **concept map in prose or table**: what the architect/client explicitly said, what built evidence can be seen, and what cannot be inferred;
- **spatial organisation**: public plaza, lobby, vertical circulation, gallery floors, theatres, library, and their documented relationships;
- **section and ground**: what is lifted, enclosed, opened to light, or connected to landscape, using official photos/plans/sections;
- **material and structural expression**: how documented choices such as lightweight panels or long-span arches shape the built character without claiming a design chronology;
- **selection or regulatory context** that demonstrably framed the project.

State plainly: “在本页查阅的公开资料中未见逐步体块生成图或设计推演记录。” Do not then smuggle an invented sequence back in through arrows, numbered steps, or reverse-engineered “moves”.

### Section drawing

Place the section near the system-integration explanation. The caption should identify the systems visible in the section and what the drawing proves.

### Photo evidence

Use photos to verify occupation, materials, construction, maintenance, or public use. Do not use a hero rendering as evidence of post-occupancy performance.

### Editorial diagrams

Use only to clarify a relationship already explicit in evidence: a dated timeline, documented roles, measured comparison, or stated concept. Label them as “editorial interpretation”, cite the basis, and state what they do not prove. They must never substitute for missing sketches, massing-generation steps, optional schemes, structural iterations, or construction sequences. A warning label does not make speculative content acceptable.

## 4. Component Patterns

Useful components:

- metric cards for a small set of key figures;
- six research-question cards;
- reading-path cards;
- original massing-sequence grid (optional; only when official artifacts exist);
- concept/evidence correspondence table or documented spatial-theme cards when no process diagrams exist;
- wide section figure;
- two- or three-column evidence gallery;
- timeline with dated events;
- evidence/tension cards;
- data-discrepancy table;
- source ledger with evidence tags;
- **theory-dialogue panel** (section `07`): a two-column callout (stacking to one column on narrow screens) pairing "reads this as supporting…" against "reads this as undermined by…", each side citing the specific evidence item(s) it is based on. Use it only when a real tension exists in the sources (a critic disputes another, or the evidence itself cuts both ways) — do not manufacture a fake debate to fill the panel. If no real tension exists, state the single reading plainly instead of forcing a two-column layout;
- **teaching card** (section `08`): principle (one line, imperative), evidence pointer(s), a self-check question styled distinctly (e.g. a "Ask yourself:" label), a falsification condition, and an optional counter-example sub-block. Six cards per dossier, consistent with the previous "six transferable actions" cadence — restructured for teaching rather than summary.

Avoid a page that is only oversized headings, decorative cards, or marketing copy.

### Theory dialogue markup

```html
<div class="theory-dialogue">
  <div class="reading reading--for">
    <h4>Reads as supporting [named position]</h4>
    <p>… claim tied to evidence …<sup><a class="cite" href="#src-9">[9]</a></sup></p>
  </div>
  <div class="reading reading--against">
    <h4>Reads as undermined by …</h4>
    <p>… counter-claim tied to evidence …<sup><a class="cite" href="#src-14">[14]</a></sup></p>
  </div>
</div>
```

### Teaching card markup

```html
<div class="teaching-card">
  <h4>01 — [imperative principle]</h4>
  <p class="evidence">Evidence: … <sup><a class="cite" href="#src-5">[5]</a></sup></p>
  <p class="self-check">Ask yourself: …</p>
  <p class="falsifies-if">This fails if: …</p>
  <p class="counter-example">Counter-example: … <sup><a class="cite" href="#src-20">[20]</a></sup></p>
</div>
```

## 5. Citation and Caption Pattern

Inline citation:

```html
<sup><a class="cite" href="#src-1">[1]</a></sup>
```

Image caption:

```html
<figcaption>
  What the image documents.
  <a href="https://original-source.example" target="_blank" rel="noopener">Source: official project page</a>.
</figcaption>
```

Source list:

```html
<li id="src-1">
  <a href="https://original-source.example">Publisher | Title</a>
  <span class="source-meta">Language; date/version; access date; claims supported.</span>
</li>
```

### Editable sources add-on

Append the fragment in `assets/sources-addon.html` to the end of the `10 Sources` section. It provides a “补充链接” list with “＋ 添加链接”, delete, and “复制全部”. Keep it visually subordinate to the numbered evidence ledger:

- the `<ol class="sources">` items and `src-*` ids remain the citation system;
- user additions go into a separate list, keyed in `localStorage` as `dr-sources:<data-page-id>`;
- use the page filename as `data-page-id` for hand-written pages, or a stable generated id for skeleton pages;
- accept only `http:` and `https:` URLs, normalising bare domains to `https://`;
- store and render user text as text, never as HTML;
- provide a no-JavaScript fallback: the numbered ledger and page remain fully readable.

The add-on is a reader convenience, not an evidence upgrade. User-added links stay “unreviewed leads” until they are checked and, if used for a claim, promoted into the numbered ledger with language and date notes.

### Directory-generated skeletons

When a directory page creates a page from a pasted link or text, the generated file is a research skeleton, not a dossier:

- title it clearly as auto-generated and mark status “待研究”;
- include `00–10` placeholders, the supplied link as `src-1`, the editable-sources add-on, and a button copying a `$design-research` prompt;
- mark every section “待补充” and state that placeholders are not findings;
- verify automatically inferred firm names and project titles are editable, because URL slugs and media headlines are only guesses;
- replace the skeleton with a researched page before treating it as part of the evidence library.

## 6. Writing Rules

- Lead with the project problem, not the architect biography.
- Use captions to explain decisions, not to describe colors.
- Keep paragraphs focused on evidence and consequences.
- State trade-offs and maintenance burdens.
- Separate designed capacity, targets, and measured outcomes.
- End with transferable questions, not a slogan.
- Name the theoretical tradition before judging; never praise or criticize without a checkable reason.
- Every teaching card must be falsifiable: state what would make it wrong.

## 7. Final QA

Run `scripts/validate_project_page.py`. Then check visually:

- no horizontal overflow on desktop or narrow screens;
- images load from relative paths;
- captions and source links do not break layout;
- long tables scroll on narrow screens;
- anchors in the table of contents resolve;
- return and pager links resolve;
- `10 Sources` contains the editable-sources add-on and its `data-page-id`;
- generated skeleton pages are visibly labelled “待研究” and contain no invented findings;
- no unresolved template tokens or unfinished task markers remain;
- section `07` contains no evaluative claim without a citation pointing at the evidence it is read against, and attributed-critic quotes are distinguished from the dossier's own reading.
