# The Product Photo Prompt Formula

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/X3070968507/makefun-product-photo-0843b/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/X3070968507/makefun-product-photo-0843b/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

A reusable fill-in AI image prompt formula that turns any small product into a studio-quality e-commerce photo: every photographic decision (product, background, angle, lens, lighting, style, props, quality, negative) is a named slot with practical options, plus one fully filled example for a matte sage ceramic espresso cup. Swap the slots per product and keep light and angle fixed for a consistent catalog.

## Entry

> FORMULA: [product+material/color] on [background], [angle], [lens], [lighting], [style], [props], [quality], [negative]. Slots—Product: exact item/finish; Background: seamless white/gradient/lifestyle; Angle: 45° hero/eye-level/top-down/macro; Lens: 85mm f/8, undistorted; Lighting: softbox key 45° left+fill+rim, soft shadow; Style: minimal-premium/bright-marketplace; Props: one scale cue; Quality: tack-sharp, true color, 4K.
EXAMPLE (matte sage ceramic espresso cup): 'Matte sage ceramic espresso cup on seamless warm-white, 45° hero, 85mm f/8, diffused softbox left, gentle rim light, soft shadow, steam wisp, coffee beans for scale, premium minimal e-commerce, tack-sharp, true color --no hands, text, clutter, glare.' Swap slots; fix light+angle for a consistent catalog.

(778 characters, 93 words; gate 1–780 characters.)

## Run

```bash
python3 main.py
```

Writes the entry text to `/output/entry.txt` (falling back to `./output/entry.txt`) and validates it against the 780-character gate.

## Test

```bash
python3 test_entry.py
```

## License

MIT — see [LICENSE](LICENSE).
