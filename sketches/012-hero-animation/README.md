# 012 hero animation: three takes

Owner 12/23: "the hero could use an interactive animation in the white space
to the right of the paragraph text. make some ideas and show me."
Verdict (12/24): "B and C are the best. C is the coolest but B is the most
informative and actually would be better without interaction and as a kind
of slideshow." SHIPPED on the home (all three copies): B as a passive
slideshow, no tabs, no hover pause, no caption; each frame carries a
numbered one-line title above the card ("The first email goes out in your
name", "A reply is what starts the call", "Booked on your calendar, noted in
your CRM"); the cards keep only their content (from and subject; the Yes
bubble and "Calling"; the day tile, "Intro call" and the time). Leads rotate
Karen Wheeler, Marcus Doyle, John Smith. The sketch files below are the
pre-verdict interactive versions, kept for the record.

The space: on the served home (index-preview.html, the .rd variant) the lede
is 710px wide at 1440 and the ~378px column to its right is empty. Each
variant is the real hero at 1440 (the owner's copy, the real cards, the live
tokens and fonts through hero.css) with one animation in that column.
`index.html` shows all three live, scaled to the pane, with a "Use this" per
variant and the head to head. The variants are pure functions of time where
it matters, so `?t=` (A, C) and `?step=` (B) render a still frame and
reduced-motion shows one frame instead of a loop. Under 1100px the stage
drops below the lede; under 640px it is hidden.

## Variant: A, Wake the list (`variant-field.html`)

### Design stance
Show the mechanism as a living field: a list wakes as the campaign moves
through it, and a few book.

### Key choices
- Layout: about 90 grey dots in a jittered grid; a sweep crosses left to
  right every 4.2s; woken dots go blue with a tail that lasts the cycle;
  ~13% turn green with a check and a ring as the front passes.
- Interaction: the pointer wakes dots within 62px; a click fires a radial
  sweep from that point.
- Canvas, ~60 lines, 30fps cap, pauses off screen.

### Trade-offs
- Strong at: "the page is alive"; zero honesty risk (no UI drawn); reads in
  two seconds.
- Weak at: says nothing about email or booking order; abstract.

## Variant: B, One lead, three steps (`variant-story.html`)

### Design stance
Tell the story concretely, in the product's own shapes: the email, the reply,
the booked call.

### Key choices
- Layout: three tabs (Email, Reply, Booked) over one card, 184px tall.
- Content: the first email in the real shape (the agency's follow-up team,
  a name-first subject, the "Reply YES and our AI assistant calls you right
  away" ask from the live template), the lead's "Yes", the call, then a day
  tile with the time and the note back on the timeline. Three leads rotate.
- Interaction: hover pauses; a tab or a click steps.

### Trade-offs
- Strong at: the only take that explains the product without words; shows
  email first and a call only after a reply, which the copy claims.
- Weak at: the payoff needs a few seconds; the calendar tile is a generic
  illustration (not a Hayes screen, by the owner's product-picture rule);
  the ask chip carries the words "AI assistant" (the email's own words; the
  owner's hero rule on "AI" may want it kept out of the hero).

## Variant: C, The pulse (`variant-pulse.html`)

### Design stance
The mood as line art: the CRM at the center, a pulse reaching its leads.

### Key choices
- Layout: a hub, 15 nodes on faint spokes; a ring expands every 3.4s; nodes
  it passes light up, ~22% book (green check) on alternating pulses.
- Interaction: the hub eases toward the pointer; nodes drift away from it.

### Trade-offs
- Strong at: elegant, brandy, cheap.
- Weak at: the vaguest; decorates the headline rather than adding to it.

## Head to head

See `index.html` for the table. Recommendation: B for comprehension, with A's
pointer wake as a background layer if the owner wants both.
