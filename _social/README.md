# Ana's social post style (Instagram, Facebook, LinkedIn)

Read this before making any post for Ana's own brand. Reference: `reference/07-spletne-strani-01..06.png` (her published carousel). Build every post with `ana_post.py`, which reproduces that carousel's layout exactly.

## The cursor line (most important)
- The coral line at the bottom is the **cursor**, Ana's signature element. It must be on **every slide**.
- It has **the same wave on every slide**: `y = 1164 - 50*sin(2*pi*x/1080)`, 11 px stroke, coral `#E85D3F`. Because it starts and ends at the same height, the slides join into one continuous line when you swipe.
- **Cover (slide 1):** the line fades in from the left (`kind="start"`), so the cursor "starts". This must match the cover of every other post in the grid.
- **Middle slides:** plain wave. On some of them (in the reference, slides 2 and 5) the line makes a small **loop** (`kind="loop"`). The loop is ONE continuous stroke traced from reference slide 02: the line rises from the wave at x~230, goes up the right side, over the top (y~958), down the left side, crosses itself at about (280,1112), dips a little below the wave and blends back into it by x~800. Never draw it as a separate circle stuck onto the wave (Ana flagged that as broken).
- **Last slide:** the line ends in a small **curl going up to a dot** at about (910, 1150), so the cursor "stops" (`kind="end"`).
- Text never overlaps the line: keep content between y=160 and y=1060.

## Fixed layout on every slide
- Canvas 1080x1350 (4:5).
- Background: white with a soft grey shading at the top (`background()`).
- Thin coral corner brackets top left and top right (72 px in, 48 px arms, 3 px stroke).
- `01 / 06` counter in Geist Mono at the top centre.
- `povlecite →` in coral mono at the bottom right on every slide except the last one. The last slide has `ANASERCER.COM` in grey mono at the bottom centre instead.

## Type and copy
- Font: Geist (the website font). Headlines are Geist 800 with tight letter spacing, centred.
- A headline has a first part in spruce green `#3A4A2E` and a last part in coral.
- Labels are Geist Mono uppercase, letter-spaced grey, with a short coral dash under them.
- **Very little text:** most slides are only a headline. A body line is at most one or two short lines.
- Lists go in outlined pills (white with a grey border, green text). The CTA is a coral pill button with dark text.
- Copy addresses the reader formally ("vi": Vaša, Pokažite, Pišite mi). Slovenian quotes »...«. No name on slides, only anasercer.com.
- No em dashes in captions or slides.
- The grid alternates backgrounds (light / green / brown). This file covers the **light** version. For green or brown posts, keep the same cursor, brackets, counter and type, and change only the background and text colours.

## Statistics
When a post makes a claim about AI or search behaviour, back it with a real, sourced number (big coral number slide, source in small mono under it, e.g. `Vir: OpenAI, februar 2026`). Search for current figures first; say when a survey is from another country (e.g. ZDA). Prefer Slovenian data first (SURS, Eurostat for Slovenia, FDV UL Center za družboslovno informatiko): Ana's audience is Slovenian and global numbers feel less relevant to them.

## Prices
Check current prices on anasercer.com before putting a price on a slide (Nov 2026: websites from 390 €, raised from 300 € on 7 Dec 2026).

## Usage
```python
import sys; sys.path.insert(0, "_social")
from ana_post import *
im, d = frame(1, 6, "loop")   # slide index (0-based), total, cursor kind
y = centre_y(headline_h(d, "Obiskovalec se odloči") + headline_h(d, "v nekaj sekundah."))
y = headline(d, y, "Obiskovalec se odloči", GREEN)
headline(d, y, "v nekaj sekundah.", CORAL)
im.save("slide2.png")
```
See `examples/` for a full carousel.
