---
name: pixel-character-craft
description: Create or restyle pixel game characters, side-scrolling walk cycles, isometric and top-down sprite sheets, and NPC actions with Codex built-in image generation and local pose-card tools.
---

# Pixel Character Craft

Use the folder containing this file as `S`. Work in a fresh project directory for each character and cycle. Keep originals and failed attempts separate. Commands assume Python 3.10+ with Pillow and NumPy. With uv, substitute `uv run --with pillow --with numpy python` for `python`.

## Choose the pose

Use the requested camera, action, scale and design. For an unspecified four-frame walk, use a right-facing `side2` pilot. For recurring characters, inspect and reuse a supplied character reference or create one with the built-in image tool from a compatible [starter](starters/STARTER_CATALOG.json). Preserve the design across directions. For a single test cycle a written design and the pose card suffice.

| Camera | Archetype | Required strips |
|---|---|---|
| side2 | side_chibi_64 | R, four poses |
| topdown4 | chibi_32, cozy_48, studio_64, heroic_128 | S, E, N |
| iso8 | same as topdown4 | SE, S, E, NE, N |
| action2 / action4 | studio_64 | SE / SE and NE |

Find a matching card under `mannequins/<archetype>/<camera>/cards/` or [actions](mannequins/actions/ACTIONS_CATALOG.json). Use the actual files as the source of direction and frame order. Avoid mirroring readable lettering or handed props without warning the user.

## Generate a pilot

Inspect the selected files with `view_image`. Use Codex's built-in image generation tool to edit the pose card. Attach the card and any identity reference, explicitly assigning roles in the prompt. Keep the intermediate card opaque. Save the returned image in the project as a raw input. No external image API is needed. If the tool is unavailable, process an existing card or report the missing capability.

> Dress the gray poses in the card as [character]. Copy the layout, empty margins, body proportions, facing and limb positions of every pose. Keep the same face, outfit, camera and light. Draw square, flat pixel clusters with a single dark outline. Fill every gap outside the figures with solid #FF00FF. No magenta costume, shadows, labels, borders or extra figures. Keep the original aspect ratio.

For walks alternate planted feet and swing the opposite arm forward. Darken far limbs. Back views should show the back of the head. Inspect for merged frames and drift before scaling up. Retry a malformed card with a focused correction. Avoid stretching it.

## Four-frame side cycle

Use `mannequins/side_chibi_64/side2/cards/ref2_walk_R_1x4.png` or the matching idle, run or jump card. Request one 16:9 row at x centers 12.5%, 37.5%, 62.5%, 87.5%. See the [tested example](samples/codex-walk/prompt.md).

```sh
python "$S/tools/side_cycle.py" raw.png preview
```

Inspect the GIF, transparent PNG and metadata. Check four readable poses, hand visibility, contact timing and loop continuity. For a fixed expression with distracting head shimmer, compare a second run with `--lock-head` and a fresh output directory. Override the seam with `--neck-y` only after measuring the cell. Preserve intentional head motion. The GIF has a matte. Use the PNG for play.

## Other directions and actions

For each direction use a 4:3 `ref2_<cycle>_<DIR>_2x4.png` card (two rows of four, read left to right). For heroic_128 use two 16:9 cards with suffixes h0 and h1 per direction. For actions use one 1×4 card per source direction. Verify the layout visually, then extract. Example for the first isometric strip and final assembly after all five source strips exist:

```sh
python "$S/tools/extract_nb3_strip.py" --input raw/SE.png --layout 2x4 --archetype studio_64 --output strips/SE_2x4.png
python "$S/tools/assemble_sheet.py" --input-dir strips --perspective iso8 --archetype studio_64 --output out/walk.png --emit-meta
```

Use `--layout 1x4` with `SE_h0.png` and `SE_h1.png` for paired halves, or `SE.png` for an action. The extractor's legacy filename refers to the original card format. It runs locally. Inspect the first strip before generating the remaining directions. Check the QC report, alpha edges, frame order, head movement, foot contact and scale visually. Deliver the sheet, metadata and a preview. See [engine import](references/engine-import-guide.md) for runtime details.
