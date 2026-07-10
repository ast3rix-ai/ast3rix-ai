# Profile card generator

Regenerates `dark_mode.svg` / `light_mode.svg` (the neofetch-style card in the profile README).

```sh
pip install pillow
python3 tools/build_svg.py
```

- `ascii_gen.py` — downloads the GitHub avatar and converts it to ASCII art
  (args: width, crop left/right/top/bottom, contrast, brightness floor).
- `build_svg.py` — edit the `info` list in this file to change the text on the
  right side of the card (OS, languages, contact, stats), then rerun it.
