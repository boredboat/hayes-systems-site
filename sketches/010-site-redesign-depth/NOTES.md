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
  Superseded 12/23 for `../../img/ghl-app-panel.webp`: that file is now built
  by `make-ghl-app-panel.py` from the owner's real capture of the app inside
  GoHighLevel (`ghl-app-in-ghl-2026-12-23.png`, fresh account, full window).
  The script redacts the address line under the account name (owner: "kind
  of a doxx"; the name stays), splices out the empty strip between the
  sidebar and the panel (pixel-identical join), trims the dead space right
  and bottom, and writes 2000x809. This folder's own `ghl-app-panel.webp`
  remains the sandbox capture the three variants were built with.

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

## Copy pass and the comparison section (12/6, owner: "add back in the why we're different section, then review the site copy and revise it with more natural language")

Applied to `variant-d.html` and to the sandbox stand-in `index-preview.html` (kept identical apart from asset paths). Every claim was checked against the engine before wording: `PRICE_CAMPAIGN_APPT = 60`, the tapered ladder (`CAMPAIGN_MAX_EMAILS` 6, touches on days 0, 3, 6, 10, 15 and 22, so "about a month"), calls only to leads who gave written consent, weekly invoices plus the remainder at closeout, access removed at closeout.

Added section: eyebrow "How we compare", title "What we do differently." (the legacy "Database reactivation done differently." was not reused: the 12/4 ruling retires "reactivation" as a pitch), intro line, then four rows of "The usual way" next to "Our way", on the soft band between the hero and "One campaign, one fee." Mechanical checks after the pass: zero em or en dashes, zero CJK, digit tokens in the main copy are `$60` and `6` with no repeats, "AI" appears only in the FAQ answer and not in the hero, FAQ answers run 22 to 29 words, div and section tags balance, no sideways overflow at 1280 or 390, tag contrast 4.76 to 1 and 5.16 to 1.

Same sitting, earlier: the third card's icon row moved inside its `.plat-head` (its heading had sat 6px lower than the other two), the 36px logo rule narrowed to `.plat-head > img`, and the card titles were given `color:var(--ink)` (they had inherited the hero's white and were invisible on the white cards). Then, on the owner's word ("the labels on the hero cards interfere with the logos and need to go"), the three card titles were removed altogether, with the rule that styled them: the logo names the platform and the paragraph carries the rest. After that the three cards share one geometry at 1280 (mark at 27px, paragraph at 73px, button at 203px, equal heights); on the phone they stack and each takes its own height.

12/7 (owner: "the claims of no platform or similar have to go because well we made a platform"): he is right. Account clients now sign into the Hayes web app and GoHighLevel clients install the Hayes app, so "nothing to adopt", "no new software to learn" and "no extra platforms to manage" are no longer true. Still true: the client keeps their CRM and calendar, nothing is installed inside Follow Up Boss, and there is no software fee. On this page, comparison row 4's "Our way" was "There's nothing new to buy or learn. We work through the CRM and calendar you already use." and is now "You keep the CRM and calendar you already use. One app, on our site or inside your GoHighLevel, starts the campaign and shows the results. You pay for appointments, not for software." The same claim family was found on live pages, edited in the site working tree and pushed on the owner's "yes" (site 7c3833a, Pages run 47756738197 green at 00:30 EST on 12/7; both pages byte-identical live, the old phrases gone): `index.html` (the legacy home: the lede's "instead of managing another platform" and "No third-party software to keep track of or", the comparison row's "Nothing to adopt", the "Three steps. No new software to learn." heading and the "This isn't another platform to configure" intro) and `follow-up-boss.html` plus its sandbox stand-in (hero: "no extra platforms to manage" became "and your FUB stays the system of record"). Kept as true: the Follow Up Boss FAQ's "Nothing is installed in your account", which is about Follow Up Boss itself. Batteries after the edits: cutover 37, client_auth 114, judge 144, email_retirement 14, fub_standalone 35, auth_js 49, e2e STRICT 59, production DB files identical.

Line by line (before, then after):

1. **Before:** We work the old leads sitting in your CRM: consented calls and emails that book appointments straight onto your calendar. Every step shows in the app. You pay one fee, only for the appointments that land.
   **After:** We email the old leads sitting in your CRM, call the ones who want to talk, and book the appointment on your calendar. You see every step in the app. You pay a single fee per appointment, and only when they land.
2. **Before:** Connect in one sign-in. Your list is read, the campaign runs, and every reply, booking and logged call lands back on the lead's timeline in your FUB.
   **After:** Connect with an API key. We read your list, run the campaign, and every reply, booking and logged call lands back on the lead's timeline in your FUB.
3. **Before:** Install the app in your GoHighLevel. Campaigns launch and report in your sidebar, your calendar books the calls, and billing lives where you already look.
   **After:** Install the app in your GoHighLevel. Campaigns launch and report from your sidebar, and appointments land on your calendar.
4. **Before:** Paste an API key for kvCORE, HubSpot or Pipedrive, or upload your list as a CSV. The campaign reads your contacts from there and books appointments on the calendar you already use.
   **After:** Paste an API key for kvCORE, HubSpot or Pipedrive, or upload your list as a CSV. We read your contacts from there and book appointments on the calendar you already use.
5. **Before:** Appointments land on your calendar, a weekly invoice covers the week you're in, the remainder bills at closeout, and the report wraps it all up. Everything shows in the app.
   **After:** Appointments land on your calendar. You're invoiced weekly while the campaign runs, the remainder bills at closeout, and a closeout report wraps it all up. The invoices and the report are in the app.
6. **Before:** You pay one fee for appointments that land on your calendar. No per-minute charges, credits or surcharges. One campaign, one weekly invoice, and the final remainder at closeout.
   **After:** You pay one fee for each appointment that lands on your calendar. There's no subscription, no setup cost and no per-message charges.
7. **Before:** A voice agent places the calls, and only to leads who gave written consent. When someone answers, an agent takes the call, and the booking lands on your calendar within minutes.
   **After:** Our AI assistant makes the calls, and only to leads who gave written consent. When someone answers, it books the appointment on your calendar.
8. **Before:** We read your list and never modify it. Replies, bookings and logged calls appear on the lead's timeline in your own platform, and every connection is revoked at closeout.
   **After:** We read your contacts and never change them. Replies, bookings and logged calls show up on each lead's timeline in your CRM, and we remove our access at closeout.
9. **Before:** Anytime, from the app. Pause holds your place, stop ends the campaign with an invoice for the week you're in and a closeout report of everything that ran.
   **After:** Anytime, from the app. Pause keeps your place. Stop ends the campaign, bills the week you're in, and sends a closeout report of everything that ran.
10. **Before:** Your payment details are saved. Your campaign setup continues by email - nothing is charged until appointments land on your calendar. / No problem - the card setup was cancelled. The link in your email works any time you are ready to try again.
    **After:** Your card is on file. You are only billed for appointments that land on your calendar. / No problem. The card setup was cancelled, and the link in your email works any time you are ready to try again. (The card-setup return note, shown only with `?billing=`; the live legacy `index.html` still carries the old "setup continues by email" line until the new home ships.)
