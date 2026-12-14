"""make.fun entry: a repeatable prompt recipe for catalogue product shots."""

import pathlib

# Bounty gate: keep the entry between 1 and 780 characters, under 120 words.
ENTRY = (
    "RECIPE: [item+finish] on [backdrop], [viewpoint], [lens], [lighting], "
    "[mood], [prop], [quality], [exclusions]. Backdrop: plain white, gradient, "
    "or lifestyle scene. Viewpoint: three-quarter hero, straight-on, overhead, "
    "macro detail. Lens: 85mm f/8, undistorted. Lighting: diffused key left, "
    "soft fill, rim edge, faint shadow. Mood: quiet premium or bright shopfront. "
    "Prop: one scale cue. Quality: crisp, honest colour, 4K.\n"
    "CASE, sage stoneware espresso cup: 'Sage stoneware espresso cup on warm-white "
    "seamless backdrop, three-quarter hero, 85mm f/8, diffused key left, soft rim, "
    "gentle shadow, steam curl, beans for scale, quiet premium, crisp, honest "
    "colour --no hands, lettering, clutter, glare.' "
    "Keep viewpoint+lighting fixed across SKUs; swap item, backdrop, prop."
)
MAX_CHARS = 780
MAX_WORDS = 119
CAP = MAX_CHARS  # name the bundled test imports


def check(text=ENTRY):
    """Return (chars, words), raising if either gate is broken."""
    count = len(text.split())
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"length {len(text)} outside 1-{MAX_CHARS}")
    if count > MAX_WORDS:
        raise ValueError(f"{count} words, must stay under 120")
    return len(text), count


def save(text=ENTRY):
    """Write to /output/entry.txt, falling back to ./output/entry.txt."""
    for target in (pathlib.Path("/output/entry.txt"), pathlib.Path("./output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry to either output location")


def main():
    chars, words = check()
    where = save()
    print(ENTRY)
    print(f"{chars} chars, {words} words (gate 1-{MAX_CHARS}) -> {where}")


if __name__ == "__main__":
    main()
