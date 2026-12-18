# Pixel Character Craft for Codex

Adapted from [cayden970207/nb3-pixel-character-craft](https://github.com/cayden970207/nb3-pixel-character-craft), part of [Pixel Barista](https://github.com/cayden970207/pixel-barista). The upstream [license](LICENSE) and history are preserved.

Make side-scrolling, top-down or isometric sprite sheets. Codex edits the original pose cards with built-in image generation. Local Python tools extract the frames, mirror directions and check alignment.

![Four-frame right-facing walk](samples/codex-walk/cycle.gif)

[Transparent sheet](samples/codex-walk/cycle.png) · [Generation prompt](samples/codex-walk/prompt.md) · [Frame measurements](samples/codex-walk/cycle.meta.json)

The new [side cycle tool](tools/side_cycle.py) packs a right-facing pose card into a two-row sheet, a GIF and a metadata file. It checks aspect ratio, background, empty slots and movement. Face stabilization is optional. Use Python 3.10+ with Pillow and NumPy, or uv. The upstream examples and filenames that mention NB3 describe the original workflow.

## Install in Codex

Ask Codex to run the following request.

> Use $skill-installer to install the repository root of https://github.com/juliarainbowx/pixel-character-craft as `pixel-character-craft` (path `.`, explicit name `pixel-character-craft`).

## Try it

> Use $pixel-character-craft to make a four-frame walk for a tiny florist in a yellow raincoat. Show a GIF and export a transparent 64 px per cell sprite sheet.

See [SKILL.md](SKILL.md) for the workflow and commands. The image tool runs inside Codex. The local scripts need no image provider keys.

## Related Codex skills

[pixel-scene-craft](https://github.com/juliarainbowx/pixel-scene-craft) · [pixel-water-and-25d-layers](https://github.com/juliarainbowx/pixel-water-and-25d-layers)
