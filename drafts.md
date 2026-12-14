# Draft notes — product photo prompt recipe

## Approach
A catalogue shot stays consistent when most slots are frozen and only a few
change per item. The entry therefore lists nine slots in a fixed order —
item and finish, backdrop, viewpoint, lens, lighting, mood, prop, quality
standard, exclusions — then gives a sensible default for each slot so a
reader can copy the pattern without guessing.

## Slot choices
- Backdrop: plain white for marketplaces, gradient for a softer catalogue
  feel, lifestyle scene when context sells the item.
- Viewpoint: three-quarter hero as the default; straight-on for labels,
  overhead for flat items, macro for texture or mechanism detail.
- Lens: 85mm at f/8 keeps proportions honest and the whole item in focus.
- Lighting: one diffused key from the left, weaker fill, a rim edge to lift
  the item off the backdrop, and a faint shadow to ground it.
- Mood: quiet premium or bright shopfront, chosen once per range.
- Prop: exactly one scale cue, so size reads instantly without clutter.
- Exclusions: hands, lettering, clutter, and glare are the usual failure
  modes in generated product shots, so they are named explicitly.

## Worked case
The sage stoneware espresso cup shows every slot filled in one prompt:
warm-white seamless backdrop, three-quarter hero view, the standard lens
and lighting, a steam curl and beans as the scale cue, and the exclusion
list. Swapping in a different item means rewriting only the item, backdrop,
and prop while viewpoint and lighting stay put, which is what makes a whole
range look like one shoot.

## Gates
Entry length is checked in code before writing: 1–780 characters and under
120 words. The current text is 767 characters and 102 words.
