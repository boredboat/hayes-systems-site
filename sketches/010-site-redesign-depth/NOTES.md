# 010 site redesign depth: NOTES

## The shared engine

All three variants wear the Poppins/azure marketing family only; tokens are
copied from brand/STYLE-GUIDE.md with nothing added. Both product pictures
are real captures with the Sample data tag:

- `../../img/fub-app-panel.webp` (existing, from the FUB app page).
- `ghl-app-panel.webp` (new in this folder), captured from the sandbox
  `/ghl-app.html`: top bar, the Running campaign status, the stat row
  (leads, outreach completion, emails, appointments, cost to date), the
  four campaign steps and the appointments tab. Framed like the FUB panel,
  1000px wide at 2x, 2000x1220.

The integration facts are the same in every variant, stated plainly: FUB is
self-serve connect, the campaign reads the list, replies, bookings and
logged calls write back to the lead's timeline and the client's FUB stays
the system of record; GHL is an app install, campaigns launch and report in
the sidebar and the client's calendar books the calls; on both, appointments
land on their calendar, a fee bills per landed appointment, a weekly invoice
plus the remainder at closeout, a closeout report, and calls go only to
leads who gave written consent. The other-CRM path (kvCORE, HubSpot,
Pipedrive, CSV export) sits in the terms band below the fold. Reactivation
survives only as the SEO string in the title and the hero eyebrow.

## Variant A: the split doors

Distinct: the hero routes with two equal door cards (logo, the integration
story, its own CTA), and the deep story follows as mirrored split sections:
FUB with a boxed write-back ledger, GHL on the soft band with fact cards,
terms as a two-by-two plus a consent line.
Bets on: the visitor arriving knowing their CRM. The page's only job in the
first screen is to make both doors feel equal and credible; the sections
underneath prove each door with the real capture and the exact facts.

## Variant B: the statement hero

Distinct: one centered claim, both doors as buttons, no cards in the hero.
The FUB story opens with the capture at full width and a four-tile fact row
beneath it; the GHL story runs on a navy band, capture right, facts as ruled
rows; terms are five cells on the soft band; single-column FAQ.
Bets on: the product surface doing the persuading. The claim stays short,
the captures arrive early and big, and the navy GHL band separates the two
stories by color instead of by card chrome.

## Variant C: the router table

Distinct: the claim is answered by a dense directory panel that straddles
the fold: two rows, each with logo, a one-line story and its CTA. The deep
story follows as numbered chapters (01 Follow Up Boss, 02 GoHighLevel) with
asymmetric splits, an azure-bar fact list for FUB, chips for GHL, and the
terms as a spec sheet of ruled rows.
Bets on: the directory read over the card read. A visitor who already knows
their platform picks their row and scrolls straight into their chapter; the
spec-sheet terms band reads like an operator's agreement, not marketing.

## Verification (mechanical)

- Each variant rendered at 390, 780, 1280 and 1920: no horizontal scroll, no
  clipped text, all images load, Poppins loads.
- Copy rules checked by script across all three: no em-dash or en-dash
  characters, no bare AI token in hero copy, no repeated numbers in one
  artifact (five distinct number tokens in A and B, seven in C including the
  chapter numbers), no Chinese characters.
- Both doors work in every variant: /signup.html for Follow Up Boss and
  /ghl-app.html for GoHighLevel, both resolving 200 on the sandbox.
- No existing file under site/ was modified; git status reports no change
  under site/.

## Head-to-head

| Dimension | A: split doors | B: statement hero | C: router table |
|---|---|---|---|
| First screen | Claim plus two door cards | Claim plus two buttons, capture follows fast | Claim plus a directory panel |
| Story depth | Mirrored splits, boxed ledger | Full-width capture, navy GHL band | Numbered chapters, spec-sheet terms |
| Scan speed for a CRM owner | Fast (pick your card) | Medium (read, then scroll) | Fastest (pick your row) |
| Density | High | Highest | High |
| Feel | Balanced, door-forward | Product-forward, bolder | Operator, directory-like |

My take: A is the safest carry of the approved seed's router instinct taken
deeper. B is the strongest seller if the captures hold attention, because
the product surface arrives earliest and the navy band gives GoHighLevel its
own stage. C reads the most like a tool agreement and fits the operator
brand, but the directory panel is the least conventional and the biggest
taste call. If the owner wants a hybrid: C's router table as the hero, then
B's full-width captures for the chapters.

Preview on the sandbox:
http://localhost:8778/sketches/010-site-redesign-depth/variant-a.html
(same path with variant-b.html and variant-c.html).
