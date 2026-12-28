# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "pillow"]
# ///
"""Run the designed steps on made-up photos and write results.json.

This is a trial of the design, not product code. The network does not exist
yet: its stand-in is the share of clearly yellow or brown pixels, so the
scores show what the steps do to colour, not how accurate a network will be.
`draft` is the first design, kept to compare; `now` is the one on the map.

Run: uv run try_steps.py
"""

import base64
import io
import json
from pathlib import Path

import numpy as np
from PIL import Image

GREEN, YELLOW, BROWN = np.array([.22, .52, .18]), np.array([.68, .50, .14]), np.array([.45, .30, .16])
SOIL, WEEDS = np.array([.40, .37, .34]), np.array([.27, .50, .22])
DARK, LIGHT = .1, .9  # the two fields of the card, bottom left in every photo
FARMS = ["fit", "fit", "fit", "fit", "choose", "test"]
PHOTOS_PER_FARM, TILES_PER_PHOTO = 5, 8
NOISE = np.random.default_rng(0)


def photo(size: int = 256, length: float = .42, mostly_sick: bool = False, leaf: bool = True,
          sick_colour: np.ndarray = YELLOW, ground: np.ndarray = SOIL) -> tuple[np.ndarray, np.ndarray, float]:
    """Return a made-up photo, where its leaf truly is, and the leaf's true sick share."""
    y, x = np.mgrid[:size, :size] / size - .5
    inside = ((x / length) ** 2 + (y / (length * .62)) ** 2 < 1) & leaf
    sick = np.zeros_like(inside)
    spots = np.random.default_rng(3)
    for _ in range(9):
        cx, cy, r = spots.uniform(-.28, .28), spots.uniform(-.15, .15), spots.uniform(.02, .05)
        sick |= (x - cx) ** 2 + (y - cy) ** 2 < r * r
    if mostly_sick:
        sick = (x + .25) ** 2 + y ** 2 >= .012
    sick &= inside
    pixels = np.where(sick[..., None], sick_colour, np.where(inside[..., None], GREEN, ground))
    pixels = pixels * (1 + .25 * x[..., None]) + NOISE.normal(0, .01, (size, size, 1))
    n = size // 16
    pixels[-n:, :n], pixels[-n:, n:2 * n] = DARK, LIGHT
    return pixels.clip(0, 1), inside, float(sick.sum() / max(inside.sum(), 1))


def photos() -> dict[str, tuple[np.ndarray, np.ndarray, float]]:
    """Return one photo per walkthrough id."""
    plain, inside, share = photo()
    flat = plain * .5 + .1
    flat[5, 5], flat[9, 9] = 1, 0
    return {"P1": (plain, inside, share),
            "P2": (plain * [.85, .62, .40], inside, share),
            "P3": (flat, inside, share),
            "P4": photo(size=512),
            "P5": photo(mostly_sick=True),
            "P6": photo(mostly_sick=True, sick_colour=BROWN),
            "P7": photo(length=.1),
            "P8": photo(leaf=False),
            "P9": (np.zeros_like(plain), np.zeros_like(inside), 0.0),
            "P10": photo(ground=WEEDS)}


def looks_sick(pixels: np.ndarray) -> np.ndarray:
    """Return the pixels that are clearly yellow or brown."""
    red, green = pixels[..., 0], pixels[..., 1]
    return (red > 1.05 * green) & (np.ptp(pixels, -1) > .3 * pixels.max(-1))


def tile_corners(leaf: np.ndarray, least: float) -> list[tuple[int, int]]:
    """Return the corner of every tile that is at least this share leaf."""
    return [(r, c) for r in range(0, leaf.shape[0] - 63, 64) for c in range(0, leaf.shape[1] - 63, 64)
            if leaf[r:r + 64, c:c + 64].mean() >= least]


def jpeg(pixels: np.ndarray) -> str:
    """Return a small picture as text that a page can show."""
    out = io.BytesIO()
    Image.fromarray((pixels.clip(0, 1) * 255).astype("uint8")).resize((130, 130)).save(out, "JPEG", quality=80)
    return "data:image/jpeg;base64," + base64.b64encode(out.getvalue()).decode()


def cut_out(pixels: np.ndarray, leaf: np.ndarray) -> np.ndarray:
    """Return the photo with everything but the leaf greyed out."""
    return np.where(leaf[..., None], pixels, .93)


def framed(pixels: np.ndarray, corners: list[tuple[int, int]]) -> np.ndarray:
    """Return the photo with the tiles framed and the rest faded."""
    out = pixels * .35 + .6
    for r, c in corners:
        out[r:r + 64, c:c + 64] = pixels[r:r + 64, c:c + 64]
        out[r:r + 64, c:c + 3] = out[r:r + 3, c:c + 64] = [.7, .1, .4]
    return out


def outcome(fixed: np.ndarray, leaf: np.ndarray, tiled: np.ndarray, corners: list, score: float | None, reason: str | None) -> dict:
    """Return one photo's result with a picture after each step."""
    return {"colour": jpeg(fixed), "leaf": jpeg(cut_out(fixed, leaf)), "tiles": jpeg(framed(tiled, corners)),
            "tile_count": len(corners), "score": score, "reason": reason, "found": leaf}


def draft(pixels: np.ndarray) -> dict:
    """Stretch the brightness, keep what is greener than average, average the tiles."""
    fixed = (pixels - pixels.min()) / max(np.ptp(pixels), 1e-9)
    greenness = fixed[..., 1] - (fixed[..., 0] + fixed[..., 2]) / 2
    leaf = greenness > greenness.mean()
    # The draft had no rule for a tile on the edge; half leaf is assumed.
    corners = tile_corners(leaf, .5)
    shares = [looks_sick(fixed)[r:r + 64, c:c + 64].mean() for r, c in corners]
    return outcome(fixed, leaf, fixed, corners, float(np.mean(shares)) if shares else None, None)


def now(pixels: np.ndarray) -> dict:
    """Read the card, outline the leaf, bring it to one size, weigh the tiles by leaf area."""
    n = pixels.shape[0] // 16
    nothing = np.zeros(pixels.shape[:2], bool)
    dark, light = np.median(pixels[-n:, :n], (0, 1)), np.median(pixels[-n:, n:2 * n], (0, 1))
    if (light - dark).min() < .1:
        return outcome(pixels, nothing, pixels, [], None, "card not readable")
    fixed = (DARK + (pixels - dark) * (LIGHT - DARK) / (light - dark)).clip(0, 1)
    # Stands in for the outliner that finding L6 asks about: the leaf is what differs in colour from the photo's edge.
    edge = np.median(np.concatenate([fixed[0], fixed[:, -1]]), 0)
    leaf = np.abs(fixed - edge - (fixed - edge).mean(-1, keepdims=True)).max(-1) > .06
    leaf[-n:, :2 * n] = False
    if leaf.mean() < .005:
        return outcome(fixed, leaf, fixed, [], None, "no leaf")
    ys, xs = np.where(leaf)
    side = max(np.ptp(ys), np.ptp(xs)) + 1
    if side < 128:
        return outcome(fixed, leaf, fixed, [], None, "leaf too small")
    steps = (np.arange(256) * side / 256).astype(int)
    rows, cols = ys.min() + steps, xs.min() + steps
    limit = len(pixels) - 1
    grid = np.ix_(rows.clip(max=limit), cols.clip(max=limit))
    sized = fixed[grid]
    sized_leaf = leaf[grid] & (rows <= limit)[:, None] & (cols <= limit)
    corners = tile_corners(sized_leaf, .02)
    area = [sized_leaf[r:r + 64, c:c + 64].sum() for r, c in corners]
    sick = looks_sick(sized) & sized_leaf
    shares = [sick[r:r + 64, c:c + 64].sum() / a for (r, c), a in zip(corners, area, strict=True)]
    return outcome(fixed, leaf, cut_out(sized, sized_leaf), corners, float(np.average(shares, weights=area)), None)


def shuffled_tiles() -> list:
    """Return the draft's split: per farm and photo, which group each tile is in."""
    count = len(FARMS) * PHOTOS_PER_FARM * TILES_PER_PHOTO
    groups = np.full(count, "fit", dtype=object)
    groups[NOISE.permutation(count)[:count // 5]] = "test"
    return groups.reshape(len(FARMS), PHOTOS_PER_FARM, TILES_PER_PHOTO).tolist()


def main() -> None:
    """Run both versions on every photo and compare the present one with what the map expects."""
    made = photos()
    found = {}
    for wid, (pixels, inside, share) in made.items():
        versions = {"draft": draft(pixels), "now": now(pixels)}
        for version in versions.values():
            leaf = version.pop("found")
            version["leaf_kept"] = float(leaf[inside].mean()) if inside.any() else None
        found[wid] = {"photo": jpeg(pixels), "true_share": share, **versions}

    reference = found["P1"]["now"]["score"]
    near = {"P1": found["P1"]["true_share"], **dict.fromkeys(("P2", "P3", "P4", "P10"), reference)}
    for wid, result in found.items():
        score, reason = result["now"]["score"], result["now"]["reason"]
        result["got"] = f"a score of {score:.2f}" if reason is None else f"the reason \"{reason}\""
        if wid in near:
            result["holds"] = score is not None and abs(score - near[wid]) <= .02
        elif wid in ("P5", "P6"):
            result["holds"] = score is not None and score > .5
        else:
            result["holds"] = reason is not None
        print(wid, result["got"], "holds" if result["holds"] else "DOES NOT HOLD")
    whole = [[[farm] * TILES_PER_PHOTO] * PHOTOS_PER_FARM for farm in FARMS]
    results = {"walkthroughs": found, "farms": {"draft": shuffled_tiles(), "now": whole}}
    (Path(__file__).parent / "results.json").write_text(json.dumps(results) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
