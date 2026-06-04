"""
analyze_correction_language.py
-------------------------------
For every instance folder containing an interactions.json, extracts the
Player 1 → GM correction messages (turns 2+) and detects which keywords
from each of 10 language categories appear in each turn.

Output: language_generation_output.json saved inside each instance folder.

Data structure
--------------
{
  "meta": {
    "model_pair": "...",
    "experiment": "...",
    "instance": "instance_00003",
    "total_turns": 5,
    "correction_turns_with_content": [2, 3, 4]   // turns that had non-DONE content
  },
  "categories": {
    "SIZE_SCALE": {
      "2": ["reduce", "smaller"],
      "4": ["thinner", "enlarge"]
    },
    "POSITION_SPATIAL": {
      "2": ["move", "left", "right", "center"],
      "3": ["shift", "top"]
    },
    ...                          // only turns with ≥1 match are included as keys
  }
}

Matching strategy
-----------------
Each category has:
  - stem_patterns  : list of regex strings matched with \b<stem>\w{0,6}\b
                     (catches plurals, -ed, -ing, -er, -ly, -ness, etc.)
  - phrase_patterns: list of multi-word / special regex patterns matched verbatim
                     (captured as the full match text)

All matches are lowercased and deduplicated per turn.
"""

import json
import re
import os
import glob
from collections import defaultdict

# ---------------------------------------------------------------------------
# CATEGORY DEFINITIONS
# ---------------------------------------------------------------------------
# Each category dict has two optional keys:
#   "stems"   – matched as r'\b<stem>\w{0,6}\b'  (word + optional suffix up to 6 chars)
#   "phrases" – matched as raw regex (can be multi-word, special chars, etc.)
#               The full matched string is returned as the keyword token.
#
# Stems should be the shortest unambiguous root (e.g. "reduc" catches reduce/
# reduction/reducing; "enlarg" catches enlarge/enlarged/enlargement).
# ---------------------------------------------------------------------------

CATEGORIES = {

    # ------------------------------------------------------------------ 1
    "SIZE_SCALE": {
        "stems": [
            "enlarg",   # enlarge, enlarged, enlargement
            "larg",     # large, larger, largest
            "bigg",     # bigger, biggest
            "small",    # small, smaller, smallest
            "shrink",   # shrink, shrinking, shrunk
            "reduc",    # reduce, reduced, reducing, reduction
            "increas",  # increase, increased, increasing
            "decreas",  # decrease, decreased
            "widen",    # widen, widened
            "narrow",   # narrow, narrower, narrowing
            "thin",     # thin, thinner, thinning
            "thick",    # thick, thicker, thickening
            "wider",
            "tall",     # tall, taller
            "shorter",  # shorter (avoid "short" alone—too ambiguous with "shortly")
            "extend",   # extend, extended, extension
            "stretch",  # stretch, stretched
            "compress", # compress, compressed
            "resize",   # resize, resized
            "rescal",   # rescale, rescaled
            "oversize", # oversized
            "downsize",
            "upscal",   # upscale, upscaled
            "downscal",
        ],
        "phrases": [
            r'\btoo\s+(big|large|small|wide|narrow|tall|short|thick|thin)\b',
            r'\bscale\s+(up|down)\b',
            r'\bmake\s+it\s+(larger?|bigger?|smaller?|wider?|narrower?|taller?|shorter?)\b',
            r'\b(slightly|much|far|considerably|noticeably)\s+(larger?|bigger?|smaller?|wider?|narrower?)\b',
        ],
    },

    # ------------------------------------------------------------------ 2
    "POSITION_SPATIAL": {
        "stems": [
            "mov",      # move, moved, moving
            "shift",    # shift, shifted, shifting
            "reposition",
            "relocat",  # relocate, relocated
            "left",
            "right",
            "center",
            "centr",    # centre, centred
            "above",
            "below",
            "top",
            "bottom",
            "higher",
            "lower",
            "clos",     # close, closer, closest
            "farther",
            "further",
            "inward",
            "outward",
            "offset",
            "align",    # align, aligned, alignment
            "overlap",  # overlap, overlapping
            "adjacent",
            "between",
            "toward",   # toward, towards
            "inside",
            "outside",
            "edge",
            "corner",
            "middl",    # middle
            "across",
            "upward",
            "downward",
            "diagonal",  # also shape but spatially directional
            "horizon",   # horizontal
            "vertic",    # vertical
            "perpendicular",
            "parallel",
        ],
        "phrases": [
            r'\bmove\s+(it\s+)?(to\s+the\s+)?(left|right|top|bottom|center|centre|up|down)\b',
            r'\bshift\s+(it\s+)?(to\s+the\s+)?(left|right|top|bottom|up|down)\b',
            r'\b(upper|lower)[- ](left|right|center|centre)\b',
            r'\b(top|bottom)[- ](left|right|center|centre)\b',
            r'\bto\s+the\s+(left|right)\b',
            r'\bup\s+and\s+to\b',
        ],
    },

    # ------------------------------------------------------------------ 3
    "COLOR": {
        "stems": [
            # named colors
            "red", "blue", "green", "orange", "purple", "yellow", "cyan",
            "teal", "magenta", "pink", "black", "white", "gray", "grey",
            "brown", "golden", "gold", "navy", "violet", "indigo", "maroon",
            "beige", "lavend",  # lavender
            "ochre", "salmon", "coral", "mauve", "azure", "turquoise",
            "olive", "amber", "crimson", "scarlet", "mint", "lime",
            "charcoal", "ivory", "cream", "peach", "lilac", "fuchsia",
            # relative adjustments
            "darker",
            "lighter",
            "brighter",
            "saturate",   # saturate, saturated, desaturate
            "desaturat",
            "muted",
            "vivid",
            "pale",
            "opaque",
        ],
        "phrases": [
            r'\b(color|colour)\b',
            r'\bshade\s+of\b',
            r'\bhue\b',
            r'\btint\b',
            r'\b(more|less)\s+(saturated|vibrant|muted|vivid|bright|dark|pale)\b',
            r'\bchange\s+.{0,25}(color|colour)\b',
            r'\bmake\s+.{0,20}(darker?|lighter?|more\s+\w+)\b',
        ],
    },

    # ------------------------------------------------------------------ 4
    "SHAPE_GEOMETRY": {
        "stems": [
            "round",    # round, rounded, rounder
            "circular",
            "ellips",   # ellipse, elliptical
            "oval",
            "squar",    # square, squared
            "rectangl", # rectangle, rectangular
            "triangl",  # triangle, triangular
            "polygon",
            "pentagon",
            "hexagon",
            "octagon",
            "diamond",
            "arc",
            "curv",     # curve, curved, curvature
            "straight",
            "angl",     # angle, angled
            "vertex",
            "vertices",
            "wedge",
            "sector",
            "convex",
            "concave",
            "pointed",
            "taper",    # taper, tapered
            "blunt",
            "spike",    # spike, spiked
            "jagg",     # jagged
            "sinusoidal",
            "wavy",
            "wave",
            "slope",
            "asym",     # asymmetric, asymmetry
            "symmet",   # symmetric, symmetrical
        ],
        "phrases": [
            r'\bmore\s+(circular|oval|rounded?|rectangular|triangular|pointed|curved)\b',
            r'\bless\s+(circular|oval|rounded?|rectangular|pointed|curved)\b',
            r'\bshould\s+be\s+(a\s+|an\s+)?(circle|square|triangle|rectangle|diamond|polygon|arc)\b',
            r'\bchange\s+.{0,20}shape\b',
            r'\bright[- ]angle\b',
            r'\bright[- ]angled\b',
        ],
    },

    # ------------------------------------------------------------------ 5
    "LABEL_TEXT_ANNOTATION": {
        "stems": [
            "label",    # label, labels, labeled, mislabeled
            "mislabel",
            "title",
            "annot",    # annotation, annotate
            "font",
            "legend",
            "caption",
            "tick",     # tick, ticks
            "axis",     # axis, axes
            "note",
            "header",
            "footer",
            "bold",
            "italic",
            "underlin", # underline, underlined
            "typefac",  # typeface
            "subscript",
            "superscript",
            "misalign", # misalign, misaligned
            "misplac",  # misplace, misplaced
            "repositioned",
        ],
        "phrases": [
            r'\b(x|y)[- ]axis\b',
            r'\baxis\s+(label|tick|title|value)\b',
            r'\b(missing|wrong|incorrect|extra)\s+(label|tick|title|legend)\b',
            r'\blabel\s+.{0,30}(missing|wrong|incorrect|misplaced|repositioned)\b',
            r'\btick\s+(mark|spacing|label|position)\b',
            r'\blegend\s+(entry|item|box|placement)\b',
            r'\bfont\s+(size|weight|style)\b',
        ],
    },

    # ------------------------------------------------------------------ 6
    "ADD_REMOVE": {
        "stems": [
            "add",      # add, added, adding
            "remov",    # remove, removed, removing
            "delet",    # delete, deleted
            "insert",   # insert, inserted
            "includ",   # include, included
            "exclud",   # exclude, excluded
            "omit",     # omit, omitted
            "missing",
            "extra",
            "eliminat", # eliminate, eliminated
            "replac",   # replace, replaced
            "substitut",# substitute
            "absent",
            "lack",     # lack, lacking
            "introduc", # introduce, introduced
            "append",
            "attach",
            "detach",
            "eras",     # erase, erased
            "strip",    # strip out
            "drop",     # drop (an element)
        ],
        "phrases": [
            r'\bshould\s+not\s+(be\s+there|appear|exist)\b',
            r'\bshouldn\'t\s+(be\s+there|appear|exist)\b',
            r'\b(add|insert|include)\s+(a|an|the)\b',
            r'\b(remove|delete|eliminate|erase)\s+(the|a|an|all)\b',
            r'\bthere\s+(is|are)\s+(a\s+|an\s+)?missing\b',
            r'\bno\s+(longer\s+)?visible\b',
        ],
    },

    # ------------------------------------------------------------------ 7
    "STYLE_RENDERING": {
        "stems": [
            "gradient",
            "shadow",
            "blur",
            "sharp",
            "smooth",
            "texture",
            "flat",
            "solid",
            "dashed",
            "dotted",
            "stroke",
            "opaci",    # opacity, opaque
            "transparent",
            "fill",     # fill, filled, unfilled
            "unfill",
            "outlin",   # outline, outlined
            "border",
            "grid",
            "background",
            "vignet",   # vignette
            "grain",
            "noise",
            "glow",
            "reflection",
            "shad",     # shading
            "render",
            "antialiased",
            "feather",
            "blend",    # blending
        ],
        "phrases": [
            r'\bremove\s+.{0,30}gradient\b',
            r'\bno\s+(gradient|vignette|texture|shadow|grain|shading)\b',
            r'\bflat\s+(color|colour|fill|background|solid)\b',
            r'\buniform\s+(color|colour|fill|background)\b',
            r'\b(solid|dashed|dotted)\s+(line|border|outline|stroke)\b',
            r'\bline\s+(weight|width|thickness|style)\b',
            r'\bstroke\s+(width|weight|thickness)\b',
        ],
    },

    # ------------------------------------------------------------------ 8
    "RELATIVE_COMPARISON": {
        "stems": [
            "incorrect",
            "inaccurat",  # inaccurate
            "erroneous",
            "mismatch",
            "discrepancy",
            "differ",   # differ, different, difference
            "wrong",
            "misrepresent",
        ],
        "phrases": [
            r'\binstead\s+of\b',
            r'\brather\s+than\b',
            r'\bnot\s+.{1,30}\bbut\b',
            r'\bshould\s+be\b',
            r'\bsupposed\s+to\s+be\b',
            r'\bneeds?\s+to\s+be\b',
            r'\bmust\s+be\b',
            r'\bdoesn\'t\s+match\b',
            r'\bdoes\s+not\s+match\b',
            r'\bunlike\s+the\s+original\b',
            r'\b(as\s+in|to\s+match)\s+the\s+original\b',
            r'\bcompared\s+to\s+the\s+original\b',
            r'\bnot\s+correct\b',
            r'\bwrong(ly)?\b',
        ],
    },

    # ------------------------------------------------------------------ 9
    "POSITIVE_ACKNOWLEDGMENT": {
        "stems": [
            "correct",  # correct, correctly, corrected
            "accurat",  # accurate, accurately
            "almost",
            "nearly",
            "well",
        ],
        "phrases": [
            r'\bclose\s+enough\b',
            r'\bsimilar\s+enough\b',
            r'\bonly\s+(remaining|issue|problem|discrepancy|difference)\b',
            r'\b(except|apart|aside)\s+(from|for)\b',
            r'\botherwise\s+(correct|accurate|good|fine|looks?\s+good)\b',
            r'\bother\s+than\s+that\b',
            r'\brest\s+(is|are|looks?)\s+(correct|accurate|fine|good)\b',
            r'\bimage\s+is\s+(now\s+)?(almost|nearly|very\s+close|quite\s+(close|similar))\b',
            r'\bgood\s+(match|enough|overall)\b',
            r'\boverall\s+(correct|accurate|looks?\s+(good|fine|right))\b',
            r'\bnow\s+(correct|accurate|looks?\s+(good|fine|right))\b',
        ],
    },

    # ------------------------------------------------------------------ 10
    "NUMERIC_PRECISE": {
        "stems": [
            "approximat",  # approximate, approximately
            "exactl",      # exactly, exact
            "precisel",    # precisely, precise
            "percent",
            "proportion",
        ],
        "phrases": [
            # numbers with units or coordinate notation
            r'\b\d+\.?\d*\s*(%|px|pt|mm|cm|degrees?|°)\b',
            r'\b[xy]\s*[=≈]\s*[-−]?\d+\.?\d*\b',          # x=3.2  y≈−1.8
            r'[≈~]\s*\d+\.?\d*',                           # ≈3.2  ~0.8
            r'\babout\s+\d+\.?\d*\b',
            r'\baround\s+\d+\.?\d*\b',
            r'\bnear(?:ly)?\s+\d+\.?\d*\b',
            r'\b\d+\.?\d*\s*to\s*\d+\.?\d*\b',            # 0.8 to 1.2  (ranges)
            r'\bbetween\s+\d+\.?\d*\s+and\s+\d+\.?\d*\b',
            r'\bapproximately\s+\d+\.?\d*\b',
            r'\bexactly\s+\d+\.?\d*\b',
        ],
    },
}


# ---------------------------------------------------------------------------
# Compile all patterns for each category into a flat list of
# (compiled_regex, label_type) pairs.
# label_type = "stem" | "phrase"
# ---------------------------------------------------------------------------

def _compile_category(cat_def: dict) -> list[tuple]:
    """Return list of (compiled_regex, kind) for one category."""
    compiled = []

    for stem in cat_def.get("stems", []):
        # Match the stem + up to 6 additional word chars, with word boundary
        # before.  We allow the match to end at a non-word char so compound
        # words (e.g. "grayscale") don't falsely match "gray".
        pat = re.compile(rf'\b{re.escape(stem)}\w{{0,6}}\b', re.IGNORECASE)
        compiled.append((pat, "stem"))

    for phrase in cat_def.get("phrases", []):
        compiled.append((re.compile(phrase, re.IGNORECASE), "phrase"))

    return compiled


COMPILED = {cat: _compile_category(defn) for cat, defn in CATEGORIES.items()}


# ---------------------------------------------------------------------------
# Text extraction helpers
# ---------------------------------------------------------------------------

_TAG_RE = re.compile(r'</?[A-Z_]+>', re.IGNORECASE)


def clean_text(raw: str) -> str:
    """Strip XML-style tags (DESCRIPTION, DONE, …) from content."""
    return _TAG_RE.sub(' ', raw).strip()


def is_done(content: str) -> bool:
    cleaned = _TAG_RE.sub('', content).strip()
    return cleaned.upper() == "DONE" or cleaned == ""


# ---------------------------------------------------------------------------
# Core extraction: keywords per category per turn
# ---------------------------------------------------------------------------

def extract_keywords(text: str) -> dict[str, list[str]]:
    """
    For each category, find all unique matched tokens in `text`.
    Returns {category: [matched_token, ...]} — only categories with ≥1 match.
    """
    result = {}
    for cat, patterns in COMPILED.items():
        seen = set()
        for pat, _ in patterns:
            for m in pat.finditer(text):
                token = m.group(0).lower()
                seen.add(token)
        if seen:
            result[cat] = sorted(seen)
    return result


# ---------------------------------------------------------------------------
# Main processing
# ---------------------------------------------------------------------------

def process_instance(instance_dir: str) -> bool:
    """
    Read interactions.json, extract correction turns, run keyword extraction,
    write language_generation_output.json.  Returns True on success.
    """
    interactions_path = os.path.join(instance_dir, "interactions.json")
    if not os.path.exists(interactions_path):
        return False

    with open(interactions_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    meta_raw = data.get("meta", {})
    players = data.get("players", {})
    turns = data.get("turns", [])

    # Identify who Player 1 is (role = Describer)
    p1_name = next(
        (name for name, info in players.items()
         if info.get("game_role", "").lower() in ("describer", "player 1")),
        "Player 1"
    )
    # Player 1 model name for meta
    player_models = data.get("player_models", {})
    p1_model = (
        player_models.get("0", {}).get("model_spec", {}).get("model_name", "")
        or players.get(p1_name, {}).get("model_name", "unknown")
    )

    # Build per-category turn→keyword dict
    # categories_output[cat][str(turn_number)] = [keyword, ...]
    categories_output: dict[str, dict[str, list[str]]] = {
        cat: {} for cat in CATEGORIES
    }

    correction_turns_with_content = []

    # turns[0]  = turn 1 (initial description, skip)
    # turns[1+] = correction turns
    for turn_idx_0based, turn in enumerate(turns[1:], start=1):
        turn_number = turn_idx_0based + 1  # human-readable: 2, 3, 4, …

        for msg in turn:
            if msg.get("from") != p1_name or msg.get("to") != "GM":
                continue
            content = msg.get("action", {}).get("content", "")
            if not content or is_done(content):
                continue

            text = clean_text(content)
            kw_by_cat = extract_keywords(text)

            if kw_by_cat:
                correction_turns_with_content.append(turn_number)

            turn_key = str(turn_number)
            for cat, keywords in kw_by_cat.items():
                categories_output[cat][turn_key] = keywords

    # Remove categories with zero matches
    categories_output = {
        cat: turns_dict
        for cat, turns_dict in categories_output.items()
        if turns_dict
    }

    output = {
        "meta": {
            "model_pair": meta_raw.get("results_folder", os.path.basename(
                os.path.dirname(os.path.dirname(os.path.dirname(instance_dir)))
            )),
            "experiment": meta_raw.get("experiment_name", ""),
            "instance": os.path.basename(instance_dir),
            "player_1_model": p1_model,
            "total_turns": meta_raw.get("round_count", len(turns)),
            "completed": meta_raw.get("completed", None),
            "score": data.get("Score", None),
            "correction_turns_with_content": sorted(set(correction_turns_with_content)),
        },
        "categories": categories_output,
    }

    out_path = os.path.join(instance_dir, "language_generation_output.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    return True


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main():
    import argparse

    parser = argparse.ArgumentParser(
        description="Extract correction language categories from interactions.json files."
    )
    parser.add_argument(
        "results_root",
        nargs="?",
        default=os.path.dirname(os.path.abspath(__file__)),
        help="Root folder to search for interactions.json files (default: script directory).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print what would be written without writing files.",
    )
    args = parser.parse_args()

    pattern = os.path.join(args.results_root, "**", "interactions.json")
    all_files = sorted(glob.glob(pattern, recursive=True))

    if not all_files:
        print(f"No interactions.json files found under: {args.results_root}")
        return

    print(f"Found {len(all_files)} interactions.json files.")
    success = 0
    skipped = 0

    for fpath in all_files:
        instance_dir = os.path.dirname(fpath)
        if args.dry_run:
            print(f"  [dry-run] would process: {instance_dir}")
            success += 1
            continue
        try:
            ok = process_instance(instance_dir)
            if ok:
                success += 1
            else:
                skipped += 1
        except Exception as e:
            print(f"  ERROR processing {instance_dir}: {e}")
            skipped += 1

    print(f"\nDone. Processed: {success}  |  Skipped/errors: {skipped}")
    if not args.dry_run:
        print(f"Output files written as 'language_generation_output.json' in each instance folder.")


if __name__ == "__main__":
    main()
