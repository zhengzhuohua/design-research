# Design Research

`design-research` is a Codex skill for researching architecture projects and generating visual, evidence-based HTML dossiers that pair sourced evidence with critical and philosophical commentary — so a reader learns how to design, not just what was built. It is designed for project pages, case studies, design-method analysis, critical/theoretical commentary, and an evolving personal design-resource library.

The skill treats a project as a decision chain, read on two layers:

`problem → constraints → form → systems → delivery → performance → theoretical position → design lessons`

The first six stages are the **evidence layer**: it prioritizes primary sources, original diagrams, sourced photographs, and explicit uncertainty instead of a chronological fact dump. The last two stages are the **commentary layer**: a named theoretical position with cited critics and disputed readings, then six falsifiable teaching cards a reader can test against their own project. The decision chain is a research lens, not a licence to invent decisions the sources do not record — and the commentary layer is an explicitly labeled interpretation, not a second evidence ledger.

## Canonical Structure

The structure of a dossier is part of the skill, not something recovered from a particular finished project. `references/dossier-architecture.md` defines the case-independent section contract, and `assets/project-template.html` implements it. Finished pages are used only as test cases when the framework itself changes; they are never read as layout templates.

## Evidence Before Narrative

The skill distinguishes what makers **say they intended**, what drawings and photographs **show was built**, and what the researcher **infers** across cases. A claimed design step needs a dated sketch, process diagram, model study, drawing revision, or attributable statement.

When the public record contains no step-by-step massing development, section `03` does not manufacture one. It reports the evidence gap and may instead explain documented concept motifs, programme and circulation, public-space structure, section–ground relationships, material choices, or selection history. Editorial diagrams may clarify sourced relationships such as timelines or roles, but never replace missing design-process evidence.

## Critical & Philosophical Commentary

Section `07` names the theoretical position(s) a project exemplifies or argues against — critical regionalism, phenomenology, typology, functionalism, parametricism, and more (see `references/design-theory-glossary.md`) — and presents disputed critical readings side by side with their evidence, rather than silently picking a winner. Section `08` turns the case into six **falsifiable teaching cards**: principle, evidence, a self-check question, a falsification condition, and a counter-example where one exists. `references/critical-commentary-policy.md` governs both: every evaluative claim must be either a cited critic's attributed judgment or the dossier's own clearly signed reading, and either way it must point at the specific evidence it is read against.

## Editable Sources

Every dossier ends with an `11 Sources` ledger for verified citations and a separate “补充链接” block for the reader's own leads:

- add any http/https link with an optional title and note;
- delete entries, or copy the whole list as Markdown;
- additions persist in the browser's `localStorage` under `dr-sources:<data-page-id>` and never modify the numbered evidence ledger.

The add-on lives in `assets/sources-addon.html` and is embedded in the template; it is optional progressive enhancement, so pages remain readable and printable without JavaScript.

## Directory Integration

When the library is a resource directory, the add entry can accept any link, paragraph, or firm name:

1. infer the firm and project as editable guesses (official domain, known firm names, URL slug, or text patterns);
2. create the firm section and project card directly below the existing firms;
3. open a generated research skeleton with sections `00–11`, the supplied link as `src-1`, the editable-sources add-on, and a copyable `$design-research` prompt;
4. download the skeleton into `projects/`, then replace every “待补充” with sourced content before treating it as research.

Generated pages are always labelled “待研究 / research skeleton”; they are not finished dossiers.

## Install

Copy this folder into your Codex skills directory:

```text
~/.codex/skills/design-research/
```

Then invoke it explicitly:

```text
Use $design-research to research [project] and generate a project HTML dossier.
```

The skill is also discoverable automatically because implicit invocation remains enabled.

## Quick Start

Create a new project page and asset folder:

```bash
python scripts/new_project.py \
  --title "Project Name" \
  --firm "Architecture Firm" \
  --location "City, Country" \
  --year "2025" \
  --type "Public Building" \
  --output "../projects"
```

This creates:

```text
projects/
|-- project-name.html
`-- assets/project-name/
```

Fill the template with researched content, then validate:

```bash
python scripts/validate_project_page.py ../projects/project-name.html
```

## Repository Contents

- `SKILL.md` — core operating instructions and routing.
- `references/research-framework.md` — seven-question research matrix and design-lesson extraction.
- `references/evidence-policy.md` — source hierarchy, uncertainty, language/version notes, and image attribution.
- `references/html-blueprint.md` — page architecture, visual evidence rules, and component guidance.
- `references/critical-commentary-policy.md` — rules for the critical/philosophical commentary layer: distinguishing cited critics from the dossier's own voice, naming theoretical positions, and citing evidence for every evaluative claim.
- `references/design-theory-glossary.md` — short working definitions of architectural theory positions used by the commentary layer, with evidence cues and reference voices.
- `assets/project-template.html` — generic visual project-dossier template.
- `assets/sources-addon.html` — reusable CSS/HTML/JS fragment for adding any link to `11 Sources`.
- `scripts/new_project.py` — scaffold a page and asset folder.
- `scripts/validate_project_page.py` — validate a finished or scaffolded page.
- `scripts/validate_skill.py` — validate the skill package and its scripts.
- `CHANGELOG.md` — version history for iterative private development.

## Development and Release

Keep the repository private while the workflow is still being tested. Update it from real project use:

1. identify a repeated failure or missing capability;
2. change the general rule, reference, template, or script;
3. bump `metadata.version` in `SKILL.md`;
4. record the change in `CHANGELOG.md`;
5. run `python scripts/validate_skill.py .` and `python -m py_compile scripts/*.py`;
6. commit and push.

Make the repository public only after the framework, template, and validation workflow have stabilized.
