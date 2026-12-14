"""Entry for make.fun bounty: The Product Photo Prompt Formula (u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)"""
import pathlib

ENTRY = "FORMULA: [product+material/color] on [background], [angle], [lens], [lighting], [style], [props], [quality], [negative]. Slots—Product: exact item/finish; Background: seamless white/gradient/lifestyle; Angle: 45° hero/eye-level/top-down/macro; Lens: 85mm f/8, undistorted; Lighting: softbox key 45° left+fill+rim, soft shadow; Style: minimal-premium/bright-marketplace; Props: one scale cue; Quality: tack-sharp, true color, 4K.\nEXAMPLE (matte sage ceramic espresso cup): 'Matte sage ceramic espresso cup on seamless warm-white, 45° hero, 85mm f/8, diffused softbox left, gentle rim light, soft shadow, steam wisp, coffee beans for scale, premium minimal e-commerce, tack-sharp, true color --no hands, text, clutter, glare.' Swap slots; fix light+angle for a consistent catalog."
CAP = 780

def main():
    assert 1 <= len(ENTRY) <= CAP, f"entry {len(ENTRY)} chars outside gate 1-{CAP}"
    try:
        out = pathlib.Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        out = pathlib.Path("./output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"{len(ENTRY)} chars, {len(ENTRY.split())} words (gate 1-{CAP}) -> {out}")

if __name__ == "__main__":
    main()
