# VERDICT — Site redesign phase 2: the three variants judged

Judged 2026-12-04 by glm-judge (card t_3819debb) against BRIEF.md, after the builder card
t_98700f38 finished (status done, 20:16). Every finding below comes from the judge's own
probes, not the builder's notes: Playwright loads of
http://localhost:8778/sketches/010-site-redesign-depth/variant-{a,b,c}.html at 390, 780, 1280
and 1920 px; full-page screenshots sliced into review sheets and read visually; DOM and geometry
probes; PIL pixel comparison against live app reference captures taken by the judge before the
build; git status and SHA256 manifests of the site repo taken before and after. No file under
site/ was touched outside this sketch folder; no git write command was run; no request left
localhost.

## Definition of done, item by item

| # | DoD item | A | B | C | Evidence (judge's own probes) |
|---|----------|---|---|---|-------------------------------|
| 1 | Files exist and render clean at 390, 780, 1280, 1920: no horizontal scroll, no clipped text | PASS | PASS | PASS | All three files exist and load (12 loads, 4 widths each). scrollWidth equals the viewport at every width; the clipping probes (text nodes vs viewport, element boxes vs viewport) returned zero flags. Page heights: A 6238/5455/3815/3820, B 5360/4532/3992/3998, C 5384/4737/3456/3461. Eyes-on review of every tile at 390 and 1280 plus the top half at 780 and 1920: no clipping, no overlaps, no broken images, no stray artifacts. Every candidate defect the eye review raised was re-measured and disproven (see the next section). |
| 2 | Both platform doors with working CTAs: /signup.html for Follow Up Boss, /ghl-app.html for GoHighLevel | PASS | PASS | PASS | Each variant carries "Connect Follow Up Boss" to /signup.html and "Open the GoHighLevel app" to /ghl-app.html as in-flow door CTAs at all four widths (at 390 the nav's "Get started" also points to /signup.html behind the hamburger). curl: /signup.html 200, /ghl-app.html 200, /fub-app.html 200. |
| 3 | At least two real product captures, one FUB and one GHL, each carrying the Sample data tag | PASS | PASS | PASS | Each page embeds the standing ../../img/fub-app-panel.webp (2000x1484) and the new ghl-app-panel.webp (2000x1220); both load and are visible at every width. Realness: the judge captured ghl-app.html live before the build, and the new GHL panel matches that reference pixel for content: downscaled grayscale comparison at the aligned content column gives mean-abs-diff 1.6 of 255, and every number, row and pill matches (Campaign 3, 1,847 leads, 65%, 1,204 emails, 23 appointments, $1,380, rows R. Delgado through J. Alvarez). The FUB panel is the site's standing capture and matches the live fub-app.html the same way (Campaign 1, 1,284, 58%, 2,410, 19, $1,140, rows Jordan Blake through Priya Shah). The "Sample data" tag renders on both captures in all three variants; measured position: bottom-right, 18px right inset, straddling the image's bottom edge by 13px, the established site pattern. |
| 4 | No variant pitches reactivation as a concept; the eyebrow may keep the SEO string | PASS | PASS | PASS | "reactivation" appears exactly twice per page: in the title tag and in the hero eyebrow, both the allowed SEO string ("Hayes Systems | Lead Reactivation for Real Estate Teams" and "Lead reactivation for real estate teams"). The h1s, ledes, section copy, FAQ and footer body never mention it. H1s: A "The campaign runs inside your CRM." B "Outreach in your CRM. Appointments on your calendar." C "Pick your CRM. We run the campaign there." |
| 5 | Copy rules: no em-dash characters, no AI in hero copy, no repeated numbers in one artifact, us not me | PASS | PASS | PASS | Zero em-dash characters in rendered text and in the raw source (byte-level grep, all three files). No "AI" token anywhere in the three files (whole-word grep). The duplicate-number probe over the full rendered text, alt text included, found zero repeated number tokens in each variant. First-person pronouns occur only inside FAQ questions in the customer's voice ("What happens to my CRM data?", "Can I stop a campaign?"), the same voice the live site's FAQ uses; company voice is we/your/us. Zero CJK characters. |
| 6 | The variants are genuinely distinct from each other (layout, hierarchy or narrative order), not color-rotated copies | PASS | PASS | PASS | Hero: A is two equal white door cards (549x332 each) on the gradient; B is a centered statement with the doors demoted to two stacked CTA buttons, no cards; C is a directory table, one panel with two hairline rows in three aligned columns (logo 225px, description, right-anchored CTA). Section treatments: A uses ledger rows (REPLIES/BOOKINGS/LOGGED CALLS) with a mirrored GHL band carrying three 162px fact cards; B uses a full-width FUB capture over a 2x2 CONNECT/READ/WRITE BACK/RECORD grid and a navy two-column GHL band with ruled INSTALL/LAUNCH/BOOK rows; C uses numbered chapters "01 · FOLLOW UP BOSS" and "02 · GoHighLevel" with mirrored capture sides, a 250+250 chip pair plus a full-width Book row, and a spec-sheet terms table. Distinct h1s, ledes and meta descriptions per variant. Pairwise class-sequence similarity 0.70 and shared text Jaccard 0.32 to 0.47: the integration facts are shared by design, the wrapping structures are not. |
| 7 | No existing file under site/ was modified; new files only in the sketch folder | PASS | PASS | PASS | git status taken before the build and after judging is identical: the same 7 modified files (clients.html, crm-connect.html, follow-up-boss.html, fub-app.html, help.html, login.html, onboard.html) plus untracked sketches/. Those 7 carry December 1-2 mtimes, so they predate this build. SHA256 of all 1599 files outside site/sketches/ is identical before and after. The sketch folder holds exactly BRIEF.md, NOTES.md, ghl-app-panel.webp, variant-a.html, variant-b.html, variant-c.html and this VERDICT.md. |

## Flagged by eye review, disproven by measurement

A first visual pass raised seven candidate defects. Each was re-measured in the live DOM or the
raw pixels; none is real:

1. "Red dot on the footer margin" (A, 1280): a pixel scan of the region found zero red pixels;
   the only element covering that point is the footer itself; no red color tokens exist in the
   CSS.
2. "FAQ card gap uneven, 17px vs 9px" (C, 390): measured gaps between the four accordion cards
   are 12, 12, 12.
3. "Router row 2 description collides with the GoHighLevel label" (C, 1280 and 1920): both rows'
   description columns start at the same x (362 at 1280, 682 at 1920), 28px past the 225px logo
   column, with CTA blocks right-anchored identically. No overlap at either width.
4. "Empty bottom-right cell in the GHL chapter grid" (C, 1280): Book is a full-width 512px row
   beneath the two 250px chips; there is no empty cell.
5. "Stray text fragment above the footer nav" (C, 390 full-page capture): absent from a live
   scrolled viewport capture at the same position; it was a full-page screenshot stitching
   artifact.
6. "Footer legal text clipped" (A, 1280 review sheet): the page continues past the sheet tile;
   the final line "not affiliated with or endorsed by either." renders complete.
7. "Typo hayesysstems.com / $1.140" (B and C sheets at 780): misreads of tiny text inside the
   FUB capture image; the full-resolution panel reads hayessystems.com and $1,140, and that
   text is pixels of the standing site asset, not new copy.

The two vision reads of the product panels also offered "this looks like a mockup" opinions.
Those heuristics (an empty AGENT column, a 23-vs-10 appointments badge, no browser chrome)
apply equally to the live sandbox pages the judge captured. The 1.6-of-255 pixel match against
the judge's own pre-build live capture settles the question: the panels are real captures.

## Minor notes, not DoD failures (for the owner's eye)

- A: the two door cards measure identically (549x332), but the FUB card's copy wraps one line
  longer, so its CTA button sits 24px lower than the GHL card's. Pinning the CTA row to the card
  bottom would tidy it.
- B: the fifth terms cell (Written consent) carries a leading check icon, so its title starts
  30px lower than its four siblings. It reads as intentional emphasis.
- C: the router table's 28px gutter between logo column and description column is aligned but
  tight; the "GoHighLevel" wordmark nearly fills its cell, which is why it reads as crowded at a
  glance. If C is adopted, widening the logo column would ease that.
- All three keep the seed's integrations strip, whose "WORKS WITH YOUR CALENDAR" row includes
  the fub and HighLevel logos next to Cal and Calendly. That quirk is inherited from the
  standing page, not introduced here.
- The GHL panel is a straight capture of the real campaign dashboard, so its last table row is
  cut mid-row exactly where the app's own viewport cuts it, and the SAMPLE DATA pill straddles
  the image edge by design.

## Recommendation

Look at variant C first: its directory table makes the two doors the page's literal opening
move and the 01/02 chapters carry the integration story end to end, so the owner's reaction to
it will set the frame for the calmer A and B. After that, his eye decides.
