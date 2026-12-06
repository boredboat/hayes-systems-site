# 010 — Site redesign, phase 2: the integration-first home

THE CORE: a DEEP redesign of the marketing home around the two product
integrations, Follow Up Boss and GoHighLevel. The concept-pitch home is
retired. The owner ruled: the site should stop selling the idea of
reactivation and sell the integrations. The router draft in
`site/index-preview.html` is the approved seed ("maybe — it will need a
more in depth redesign"). Take it deeper; do not re-skin it.

## Read first

- `site/index-preview.html` — the current router draft (two platform
  cards in the hero, works-with strip, campaign panel, four-question
  FAQ). This is the floor, not the ceiling.
- `site/follow-up-boss.html` — the live FUB landing. The family
  reference for what a full platform page sounds like.
- `brand/STYLE-GUIDE.md` — the system of record. Marketing surface:
  Poppins, azure, white cards on navy. There is no third look.
- `img/` — `fub-app-panel.webp` (real app shot, sample data), platform
  logos, `img/marketplace/` (GHL listing slides).
- Sandbox: `http://localhost:8778/` serves the working tree. The root is
  the preview stand-in; `/ghl-app.html` and `/fub-app.html` serve the
  real app pages with sample data.

## What "deeper" means

- Full platform story sections: one FUB section and one GHL section,
  each with the real product surface (captures), the real integration
  facts, and its own CTA. Not just hero cards.
- The GHL panel capture does not exist yet. Capture it yourself from the
  sandbox `ghl-app.html` page (campaign panel region or full page) and
  save it into this sketch folder. Tag it Sample data exactly like the
  FUB panel's tag.
- Real facts the copy must match, exactly:
  - FUB: self-serve connect, the campaign reads the list, and replies,
    bookings and logged calls write back to the lead's timeline in the
    client's FUB. Their FUB is the system of record.
  - GHL: the app installs in their GoHighLevel, campaigns launch and
    report in the sidebar, their calendar books the calls.
  - Both: appointments on their calendar, one fee for landed
    appointments, weekly invoice plus the remainder at closeout, closeout
    report, calls only to leads who gave written consent.
- The other-CRM path (kvCORE, HubSpot, Pipedrive, CSV) stays visible
  below the fold.
- "Reactivation" survives only as the campaign label or eyebrow string,
  never as the pitch.

## Deliverables

THREE distinct variants, new standalone files in this folder:

- `variant-a.html`, `variant-b.html`, `variant-c.html` — complete pages
  (nav, hero, platform sections, shared strip, FAQ, footer),
  self-contained (inline CSS; may reference `../../img/` assets), each
  rendering at `http://localhost:8778/sketches/010-site-redesign-depth/variant-X.html`.
- `NOTES.md` — a short rationale per variant: what is distinct about it
  and what it is betting on.
- The captured GHL panel image(s) in this folder, tagged Sample data.

Variants must be genuinely distinct from each other (layout, hierarchy,
or narrative order), not color-rotated copies.

## Hard rules

- The Poppins/azure marketing family only. No new tokens beyond the
  guide's.
- Real product pictures ONLY, captured from the sandbox, each with the
  Sample data tag. Never mock up a screen that does not exist.
- Copy: zero em-dashes; no AI-isms; no "reactivation" concept pitch;
  numbers never repeat in one artifact; "us" not "me"; benefit-led,
  punchy, dense not airy; no blunt "AI" in hero copy.
- No edit to any EXISTING file under `site/`. New files go only in this
  sketch folder. Do not touch `index-preview.html` or `index.html`.
- No git write command in any repository. Nothing submitted anywhere. No
  request to hayessystems.com or ops.hayessystems.com; the localhost
  sandbox only.
- English only, no Chinese characters anywhere.

## Definition of done (verified mechanically)

- The three variant files exist and render clean at 390, 780, 1280 and
  1920 widths (no horizontal scroll, no clipped text).
- Every variant carries both platform doors with working CTAs:
  `/signup.html` for Follow Up Boss, `/ghl-app.html` for GoHighLevel.
- Every variant shows at least two real product captures, one FUB and
  one GHL, each carrying the Sample data tag.
- No variant pitches reactivation as a concept. The eyebrow may keep the
  SEO string "Lead reactivation for real estate teams".
- Copy rules hold: no em-dash characters, no "AI" in hero copy, no
  repeated numbers in one artifact.
- No existing file under `site/` is modified; new files appear only in
  this sketch folder.
