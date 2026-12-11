# variant-2, "process first": what was added and why

Source: head, style block, sprite, nav shell, hero and three cards, the four comparison rows, the four approved FAQ items, footer and scripts are lifted byte for byte from site/index-preview.html (only the asset prefix changes); everything after the hero is new.
Order: nav, hero and cards (approved) | How it works | What the campaign does | On your platform | One campaign, one fee | How we compare (approved) | Your data | FAQ | the close | footer. White and soft bands alternate; navy is the nav, the close and the footer; no color outside the approved tokens.

1. Steps: the style guide's numbered step card. The three paragraphs hold the same line count in the three-column layout (7 lines from 981 to about 1060, 6 from about 1075 up).
2. Campaign: heading and four ground rules at the left; the email ladder, the consented call and the timeline write-backs stacked in one card at the right, because a sequence reads top to bottom.
3. Platform band: one section, two cards of one geometry. The Follow Up Boss capture is taller than the GoHighLevel one, so it is shown at 82.21 percent width: equal heights, and the facts and buttons line up. Both carry the Sample data tag.
4. Money: the approved heading block, plus the billing moments as a ledger (start, weekly, closeout, no-show) and one line on stopping. Every row is on the live how-it-works and Follow Up Boss pages.
5. Data: four short answers (what we see, how long it is kept, what the law keeps, what closeout changes). Closeout is said to keep the connection and the data, never the reverse.
6. FAQ adds "Which calendars can I use?" and "Will my team have to change how they work?", both answered from the old home (47 and 35 words). Question lines now wrap evenly, as the approved stylesheet already does for answers.
7. Nav gains "How it works"; "The app" points at the platform band. The footer legal drops the two statistics sentences: the page shows no figures, and they repeated the year.

Render, Chromium on the sandbox, 390 / 780 / 1280 / 1920 plus 981, 1024, 1100, 1150, and a sweep of 121 widths from 360 to 1920: no horizontal scroll, no clipped text, no element outside the viewport, 10 images and Poppins 600, 700 and 800 loaded, zero console errors, every request on the sandbox, no one-word last line in any text block. Hero text and geometry equal to the approved page at all four widths; card heads, paragraphs and buttons aligned at 1280 and 1920. Close band contrast 9.5:1 or better.
Copy script: 55 checks, 0 failed (em and en dashes 0, CJK 0, "reactivation" in the title and eyebrow only, no "no platform" family, no closeout revocation, each digit token once: 1, 2, 3, 6, 28, 60, 137, 01085, 2026, FAQ answers 22 to 47 words).
Links: 33 links and 1 button; 12 HTTP targets all 200, every anchor has its target; the 2 mailto links carry the approved footer address and are not HTTP.
Left undone or worth knowing: checked in Chromium with DejaVu Sans only (the installed Firefox build does not match Playwright); the two story paragraphs hold two lines of height so other system fonts stay aligned. The sandbox rewrites the home page's GoHighLevel door to the production app; this page is served plain, so its /ghl-app.html opens the sandbox copy.
