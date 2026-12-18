# Barista walk

The Codex built-in image tool edited [the upstream pose card](../../mannequins/side_chibi_64/side2/cards/ref2_walk_R_1x4.png) with an opaque background.

> Edit the provided gray mannequin pose card into an original finished pixel-art character walk cycle for a side-scrolling game. Preserve its 16:9 wide canvas and EXACTLY the same positions and scale, negative space above, same four evenly spaced figures in ONE horizontal row, centered at 12.5%, 37.5%, 62.5%, 87.5% of canvas width. Each figure is a frame of the SAME tiny espresso barista walking right. Follow the four reference leg and arm poses in order: near boot planted and far leg bent passing, far boot forward near arm forward, far boot planted and near leg lifted passing, near boot forward near arm back. Shade far limbs darker. Make all four poses distinct. Keep the same huge round head and tiny body proportions of reference, both eyes visible looking to the right, with a chestnut bob, little forest teal newsboy cap with a small gold badge, warm tan face, rosy cheeks, cream shirt, short teal apron with a brass button and brown boots. Identical head and outfit in every frame. Crisp economical retro 16-bit pixel art with chunky square pixel steps, dark espresso 1 pixel outlines, flat limited palette, no smoothing or gradients. Target a 192 by 108 logical pixel grid, enlarged. Keep all soles on the same ground line. Preserve solid flat pure chroma magenta #FF00FF everywhere outside sprites, including gaps. No shadows, scenery, swatches, lines or labels.

The tool returned a 1672 × 941 PNG. Save a new result as `raw.png` and run this from the repository root to pack it. Inspect the neck position in the new strip before reusing row 37.

```sh
uv run --with pillow --with numpy python tools/side_cycle.py raw.png walk --lock-head --neck-y 37
```

The example has four different poses, a fixed head, and a common baseline at row 59. Its second row mirrors the first. The GIF shows the first row at 180 ms per frame. New generations will vary.
