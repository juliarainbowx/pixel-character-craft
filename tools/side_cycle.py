"""Pack one built-in image generation pose card with the upstream sprite tools."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image
from assemble_sheet import assemble_sheet
from extract_nb3_strip import extract_4_frames_auto_pitch


def pack(raw, out, *, lock_head=False, neck_y=None):
    with Image.open(raw) as card:
        w, h = card.size
        if abs(w / h - 16 / 9) > 0.04 or w < 768:
            raise ValueError(f"Expected a large 16:9 pose card, got {w}x{h}. Regenerate without cropping.")
        for x, y in [(0, 0), (w-1, 0), (0, h-1), (w-1, h-1)]:
            r, g, b, a = card.crop((x, y, x+1, y+1)).convert("RGBA").getpixel((0, 0))
            if min(r, b) < 190 or g > 75 or a != 255:
                raise ValueError("Expected a solid #FF00FF background around the four poses.")
    if neck_y is not None and (not lock_head or not 0 <= neck_y < 64):
        raise ValueError("Use --neck-y 0..63 only with --lock-head.")
    out.mkdir(parents=True, exist_ok=True)
    paths = [out / name for name in ("cycle.png", "cycle.gif", "cycle.meta.json")]
    if any(p.exists() for p in paths):
        raise FileExistsError("Choose a fresh output directory to keep the previous cycle.")
    with TemporaryDirectory() as tmp:
        strip = Path(tmp) / "R.png"
        extracted = extract_4_frames_auto_pitch(str(raw), "side_chibi_64", str(strip))
        if any(f["h"] < 16 for f in extracted["frames"]):
            raise ValueError("A pose is missing or too small. Check the four slots.")
        report = assemble_sheet("side2", "side_chibi_64", tmp, "", str(Path(tmp) / "cycle.png"),
                                lock_head=lock_head, neck_y=neck_y)
        if not report["qc"]["pass"]:
            raise ValueError(f"Inspect or regenerate the card. QC: {report['qc']}")
        sheet = Image.open(report["output"]).convert("RGBA")
    frames = [sheet.crop((x, 0, x + 64, 64)) for x in range(0, 256, 64)]
    distinct = len({frame.tobytes() for frame in frames})
    if distinct < 2:
        raise ValueError("No movement detected. Check the pose card.")
    report.update(output=paths[0].name, distinctFrames=distinct,
                  sourceSize=[w, h], keyLeakPercent=extracted["leak_pct"], neckY=neck_y)
    # A neutral matte keeps the GIF palette independent of game transparency.
    previews = []
    for frame in frames:
        matte = Image.new("RGB", frame.size, "#fff2d9")
        matte.paste(frame, mask=frame.getchannel("A"))
        previews.append(matte.resize((320, 320), Image.Resampling.NEAREST))
    previews[0].save(paths[1], save_all=True, append_images=previews[1:],
                     duration=report["frameDurationMs"], loop=0, disposal=2)
    sheet.save(paths[0])
    paths[2].write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--lock-head", action="store_true",
                        help="Use the first head across frames only for a fixed expression.")
    parser.add_argument("--neck-y", type=int, help="Last head row within a 64px cell.")
    args = parser.parse_args()
    print(json.dumps(pack(**vars(args)), indent=2))
