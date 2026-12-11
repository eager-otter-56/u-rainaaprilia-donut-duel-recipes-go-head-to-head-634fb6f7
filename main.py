#!/usr/bin/env python3
"""Write the donut recipe entry to entry.txt in MAKEFUN_OUTPUT_DIR.

Hand-checked: dough 320+45+6+5+150+50+60+5 = 641g, i.e. 12 x 53g pieces;
glaze 180g sugar to 90g liquid (maple + espresso) dips as a thick ribbon.
"""
import os
import pathlib

ENTRY = """Maple-Espresso Brioche Donuts — Makes 12 (53g each)
Dough: 320g bread flour, 45g sugar, 6g instant yeast, 5g salt, 150ml milk at 38°C/100°F, 1 egg (50g), 60g soft butter, 5ml vanilla, oil for frying.
Glaze: 180g icing sugar, 60g maple syrup, 30ml hot espresso, 1g salt.
1. Whisk flour, sugar, yeast, salt. Add milk, egg, vanilla; mix, rest 10 min.
2. Knead 5 min; add butter a spoonful at a time; knead 6 more min until glossy and stretching translucent-thin.
3. Cover; proof 60-75 min at 24-26°C/75-79°F until doubled.
4. Divide into 12 x 53g pieces. Flatten each to an 8cm disc, about 1.5cm thick; poke a 3cm hole through the centre, stretch open.
5. Proof on floured parchment 30-40 min, until puffy, jiggling when nudged.
6. Heat 5cm oil to 175°C/347°F. Fry 3 at a time, 60-90 sec per side, until deep golden with a pale band at the middle. Drain 2 min.
7. Whisk glaze to a thick ribbon. Dip each warm donut's top, drip 5 sec, set glaze-up 10 min. Crisp-edged, soft-centred, bitter-sweet."""


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")
    os.chmod(path, 0o644)
    # Re-read and verify the gate: UTF-8 text, 1-1000 characters, not only whitespace.
    text = path.read_text(encoding="utf-8")
    assert text == ENTRY
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip()
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
