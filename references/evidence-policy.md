# Evidence Policy

Use this policy for all externally researched projects.

## Source Priority

1. **Primary sources**: official documents, standards, original data, client/architect/engineer/operator announcements, original-language versions.
2. **Authoritative secondary sources**: peer-reviewed work, professional institutions, edited media with named authorship.
3. **Index or background sources**: encyclopedias, aggregators, simplified-language summaries.

Simplified-Chinese material may be used for leads, terminology comparison, or background, but not as the sole basis for a key claim when an original-language source is available.

## Retrieval and Access (blocked, gated, or bot-protected sources)

A failed automated fetch is an **access** problem, not an evidence problem. Diagnose what blocked you before deciding that a source is unavailable, and never let a retrieval workaround change what the evidence is allowed to claim.

**Identify the block.** Check the returned body, not only the status code:

- A bot challenge is usually a small HTML shell titled “Just a moment…”, “Attention Required”, “Are you a robot?”, or “Verification required”, or it references `challenges.cloudflare.com`, `cf-chl`, or `__cf_chl`. Cloudflare and similar services frequently return it with HTTP 200, so a 200 response is not proof that you received the page.
- A bare `403`, `429`, or `503`, or a one-word body such as “Forbidden”, is a rate limit or bot filter rather than missing content.
- Distinguish these from a **404** (page moved or removed — try an archive), a **paywall** (content exists but is gated; it is not something to bypass), and a geo-block.
- Do not attempt to solve CAPTCHAs, defeat JavaScript challenges, rotate proxies, or bypass paywalls. Legitimate routes below are sufficient, and evasion is out of scope.

**Retrieval ladder — work down the list in order:**

1. **Direct fetch with an ordinary browser user-agent.** Retry once with a normal UA and inspect the body to confirm whether it is the article or a challenge shell.
2. **Wayback Machine.** Query the availability API (`https://archive.org/wayback/available?url=<url>`). If the newest snapshot is a 404 (common after a site redesign), query the CDX API for the exact URL — include scheme and full path — with `output=json&filter=statuscode:200&limit=20`, and pick the snapshot closest to the publication date. Fetch it as `https://web.archive.org/web/<timestamp>id_/<url>` for the unmodified capture, or `https://web.archive.org/web/<year>/<url>` to follow a redirect to the nearest snapshot. If you see `429 Too Many Requests` or “Internet Archive: Temporarily Offline”, back off and retry later; do not hammer the endpoint in a loop.
3. **Authorised republication.** Practices and their PR agencies often license the official press release and its drawings/photographs to trade sites (gooood, ArchDaily, Dezeen, designboom, and local equivalents). Look for a credit such as “provided by <practice>” or “授权转载”, which makes the republication usable as a faithful copy of the primary statement. Record both the canonical original URL and the republication URL you actually verified against.
4. **Independent professional and reference sources.** Engineering and architecture press (CIBSE Journal, Architects' Journal, etc.) for technical detail and criticism; Wikipedia and the Wikimedia Commons API (`prop=imageinfo&iiprop=url|size|extmetadata&iiurlwidth=<w>`) for timeline cross-checks and freely licensed imagery. Use encyclopedias as indexes and corroboration, never as the sole basis for a key claim.
5. **Browser rendering.** When a JavaScript challenge or client-rendered page is the only obstacle, use a headless Chrome / Playwright / in-app browser session. This is a rendering step, not a licence to bypass CAPTCHAs or paywalls.

**Record what happened.** In the source ledger, note the access method or blocked status alongside the source: `direct fetch blocked (Cloudflare challenge)`, `verified via Wayback snapshot <date>`, `verified via authorised republication at <URL>`, or `paywalled; not read directly`.

- Keep the **original URL as the canonical link**; add the archive or republication URL as the verification route rather than replacing it.
- Never claim to have read a page you could not access. If the only route is a citation inside another source, say “经 <source> 转引/核对” and treat the underlying claim as **Not verified** unless a second independent source confirms it.
- Do not fill an inaccessible source's gaps from plausibility.

**The reader's access is separate from yours.** A Cloudflare or bot challenge targets automated scraping, not people: the page normally opens and reads fine in an ordinary browser. A source that blocked your script is therefore **not** a dead link — keep its original URL in the source list and reader links, with a short note that automated access is blocked while human access works. The same applies to paywalled links: keep them, label them as paywalled, and do not quote text you could not read. Remove a link only when it is genuinely dead (404 with no archived copy) or its content cannot be attributed.

## Language and Version

For each source, record:

- original language;
- publication date or version date;
- access date if the page is undated;
- whether the source is a proposal, construction document, as-built description, later interview, or measured report.

When versions conflict, prefer the original-language primary source and explain the difference.

## Uncertainty

Use explicit labels:

- **Confirmed** — directly supported by a primary or strong professional source.
- **Reported** — attributed to a named media or interview source.
- **Estimated / target** — a feasibility estimate, ambition, or design capacity.
- **Not verified** — the needed primary evidence was not found.

Do not fill an evidence gap with a plausible-sounding detail.

## Design Process and Massing Claims

- A design-process claim describes how the project came to be: what inspired a move, which option came first, which constraint changed the form, or what sequence produced the massing. Treat it as a factual claim requiring a record.
- Acceptable records include dated sketches, official process or massing diagrams, model-study photographs, competition boards, drawing revisions, presentations, and attributable statements by named architects, clients, or engineers.
- Separate **stated intent** (“the architect said the tree canopy inspired the building”), **documented outcome** (photographs and drawings show a lifted canopy and planted roof), and **analyst synthesis** (“this suggests a transferable strategy”). Only the first may be reported as intent; only the second as built fact; the third must be framed as interpretation.
- If the available public record contains no step-by-step design development, write “在本页查阅的公开资料中未见……” and stop. Omit the generation subsection or replace it with another sourced topic such as programme organisation, circulation, public-space structure, concept statements, material choices, or selection history.
- Never reverse-engineer finished features into an ordered set of design moves. Phrases such as “先……再……最后……” require dated evidence for that order, not merely components visible in the completed building.
- An editorial diagram may explain a sourced timeline, organisation, measured comparison, or explicitly stated concept. Labelling a speculative massing drawing as “editorial interpretation” does not make it acceptable.
- Method-synthesis cards are the researcher's transferable lessons. Do not attribute them to the original designers as their actual procedure without evidence.

## Briefs, Drawings, and Technical Claims

- Do not call a reconstructed brief the original brief.
- Do not call a competition diagram a construction drawing.
- Do not claim a BIM level, drawing standard, calculation result, fire strategy, or construction sequence without evidence.
- Do not present a proposal or prototype as a built system.

## Numbers and Definitions

Create a data-notes section when figures differ. Explain whether differences come from:

- design capacity vs measured operation;
- gross vs net area;
- building height vs program length;
- annual target vs early trial;
- combined household equivalent vs separate electricity/heat metrics;
- different dates or project stages.

Use a range or a clearly defined preferred figure when a single number would mislead.

## Quotations

- Use short quotations only when the wording matters.
- Keep the original language available in the source list or caption.
- Attribute the speaker and the publication context.
- Do not turn a paraphrase into a quotation.

## Images and Drawings

- Prefer official architect, client, operator, or competition sources.
- Keep the source page and original caption/credit.
- Do not remove watermarks or crop out attribution.
- Save images locally only when it improves stability or offline use; note that copyright remains with the original creator.
- If an image cannot be verified or reused appropriately, use a linked reference instead of an unattributed image.
- Editorial diagrams may clarify only relationships already explicit in the evidence. They must be labeled as interpretations, cite what they are based on, and must not simulate missing sketches, massing sequences, or technical workflows.

## Criticism and Externalities

A complete dossier includes criticism where credible evidence exists:

- emissions or resource consumption;
- supply-chain dependence;
- cost and maintenance;
- exclusion or unequal access;
- visitor or revenue uncertainty;
- performance gaps between target and operation.

Do not balance criticism with generic praise. Use specific evidence for both.
