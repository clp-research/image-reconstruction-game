#!/usr/bin/env python3
"""
Compact variant with descriptions — matplotlib-based, one PDF per instance.

Same compact image layout (turn1 | turn2 | … | mid | … | turn(n-1) | turn(n),
max 5 images per row) but with the Player-1→GM description text placed
directly below each image.

Text source:  interactions.json  in each instance folder.
              Only the Player 1 → GM message per turn is used.
              <DESCRIPTION>…</DESCRIPTION> tags are stripped.

Outputs:  <repo>/generated_images_with_text/<experiment_short>/<instance>.pdf
Script:   <repo>/scripts/generate_instance_pdfs_with_text.py
"""

import re
import json
import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.backends.backend_pdf import PdfPages
from PIL import Image
import numpy as np

# ── Paths ─────────────────────────────────────────────────────────────────────
SCRIPT_DIR  = Path(__file__).resolve().parent
REPO_DIR    = SCRIPT_DIR.parent
RESULTS_DIR = REPO_DIR / "multimodal_image_reconstruction" / "results"
OUTPUT_DIR  = REPO_DIR / "generated_images_with_text"
OUTPUT_DIR.mkdir(exist_ok=True)

# ── Layout constants ──────────────────────────────────────────────────────────
FIG_WIDTH      = 38          # inches landscape — wider gives Qwen paired row bigger images
IMG_ROW_HEIGHT = 4.5         # inches — image portion per model-pair row
TXT_ROW_HEIGHT = 5.5         # inches — text portion per model-pair row
SAVE_DPI       = 150
LABEL_BG       = "#e8e8e8"
TEXT_WRAP_COLS = 55          # characters per wrapped line

# ── Helpers ───────────────────────────────────────────────────────────────────

def get_model_pairs() -> list[str]:
    return [
        p.name for p in sorted(RESULTS_DIR.iterdir())
        if p.is_dir() and "--" in p.name and not p.name.startswith("__")
    ]

def shorten_model_name(name: str) -> str:
    name = re.sub(r"-t\d+\.\d+", "", name)
    name = name.replace("Qwen3-VL-30B-A3B-Instruct", "Qwen3-VL-30B")
    name = name.replace("gpt-image-1.5", "gpt-img-1.5")
    name = name.replace("-nanobanana", "")
    return name

def get_experiments(model_pair: str) -> list[str]:
    d = RESULTS_DIR / model_pair / "multimodal_image_reconstruction"
    return sorted(p.name for p in d.iterdir() if p.is_dir()) if d.exists() else []

def get_instances(model_pair: str, experiment: str) -> list[str]:
    d = RESULTS_DIR / model_pair / "multimodal_image_reconstruction" / experiment
    return sorted(
        p.name for p in d.iterdir()
        if p.is_dir() and p.name.startswith("instance_")
    ) if d.exists() else []

def get_generated_images(model_pair: str, experiment: str, instance: str) -> list[Path]:
    d = (RESULTS_DIR / model_pair / "multimodal_image_reconstruction"
         / experiment / instance / "generated_images")
    if not d.exists():
        return []
    return sorted(d.glob("*.png"), key=lambda p: int(p.stem))

def get_original_image(model_pair: str, experiment: str, instance: str) -> Path | None:
    base = RESULTS_DIR / model_pair / "multimodal_image_reconstruction" / experiment / instance
    for ext in ("original.jpeg", "original.jpg", "original.png"):
        p = base / ext
        if p.exists():
            return p
    return None

def get_description(model_pair: str, experiment: str, instance: str,
                    turn_idx: int) -> str:
    """
    Extract the Player 1 → GM description text for the given (0-based) turn
    from interactions.json.  Strips <DESCRIPTION> / </DESCRIPTION> tags.
    Returns empty string on any error.
    """
    path = (RESULTS_DIR / model_pair / "multimodal_image_reconstruction"
            / experiment / instance / "interactions.json")
    if not path.exists():
        return ""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        turns = data.get("turns", [])
        if turn_idx >= len(turns):
            return ""
        for msg in turns[turn_idx]:
            if msg.get("from") == "Player 1" and msg.get("to") == "GM":
                content = msg.get("action", {}).get("content", "")
                if isinstance(content, str):
                    # Strip tags
                    content = re.sub(r"</?DESCRIPTION>", "", content,
                                     flags=re.IGNORECASE).strip()
                    return content
    except Exception:
        pass
    return ""

def experiment_to_short(experiment: str) -> str:
    return re.sub(r"_short_no_thought$", "", experiment, flags=re.IGNORECASE).lower()

def format_page_label(experiment: str, instance: str) -> str:
    name = re.sub(r"_\d+_short_no_thought$", "", experiment, flags=re.IGNORECASE)
    parts = name.rsplit("_", 1)
    exp_label = " · ".join(parts) if len(parts) == 2 else name
    inst_num = int(instance.split("_")[-1]) + 1
    return f"{exp_label} · instance #{inst_num}"

def load_image(path: Path) -> np.ndarray | None:
    try:
        return np.array(Image.open(path).convert("RGB"))
    except Exception:
        return None

def select_indices(n: int) -> tuple[list[int], int | None, bool, list[int]]:
    if n == 0:
        return [], None, False, []
    if n <= 5:
        return list(range(n)), None, False, []
    return [0, 1], n // 2, True, [n - 2, n - 1]

# ── Per-model-pair placement helpers ─────────────────────────────────────────

def _place_mp_row(fig, img_gs, txt_gs, col_offset: int,
                  model_pair: str, experiment: str, instance: str) -> None:
    """Populate one model-pair's image + text columns inside a shared band."""

    # Label cell (image band)
    ax_lbl = fig.add_subplot(img_gs[0, col_offset])
    short  = shorten_model_name(model_pair)
    parts  = short.split("--")
    label  = "\n─\n".join(parts)
    ax_lbl.set_facecolor(LABEL_BG)
    ax_lbl.text(0.5, 0.5, label, ha="center", va="center",
                fontsize=17, fontweight="bold", linespacing=1.4,
                transform=ax_lbl.transAxes)
    ax_lbl.axis("off")

    # Label placeholder (text band)
    fig.add_subplot(txt_gs[0, col_offset]).axis("off")

    gen_imgs                               = get_generated_images(model_pair, experiment, instance)
    head_idx, mid_idx, show_dots, tail_idx = select_indices(len(gen_imgs))

    # local slot → absolute column
    IMG_SLOTS = [1, 2, 3, 4, 5, 6, 7]   # offsets within the 8-col block

    def _img(local_col: int, file_idx: int | None) -> None:
        c = col_offset + local_col
        ax = fig.add_subplot(img_gs[0, c])
        ax.axis("off")
        if file_idx is not None and file_idx < len(gen_imgs):
            img = load_image(gen_imgs[file_idx])
            if img is not None:
                ax.imshow(img, interpolation="lanczos")
                ax.set_title(f"Turn {file_idx + 1}", fontsize=15, pad=3,
                             color="#333", fontweight="bold")
        else:
            ax.set_facecolor("#f5f5f5")

    def _dots_img(local_col: int, visible: bool) -> None:
        c = col_offset + local_col
        ax = fig.add_subplot(img_gs[0, c])
        ax.axis("off")
        if visible:
            ax.text(0.5, 0.5, "…", ha="center", va="center",
                    fontsize=26, color="#888", transform=ax.transAxes)

    def _txt(local_col: int, file_idx: int | None) -> None:
        c = col_offset + local_col
        ax = fig.add_subplot(txt_gs[0, c])
        ax.axis("off")
        if file_idx is not None and file_idx < len(gen_imgs):
            desc = get_description(model_pair, experiment, instance, file_idx)
            if desc:
                wrapped = textwrap.fill(desc, width=TEXT_WRAP_COLS)
                ax.text(0.5, 0.98, wrapped,
                        ha="center", va="top",
                        fontsize=11, linespacing=1.4,
                        transform=ax.transAxes,
                        wrap=False, clip_on=False)

    def _dots_txt(local_col: int, visible: bool) -> None:
        c = col_offset + local_col
        ax = fig.add_subplot(txt_gs[0, c])
        ax.axis("off")
        if visible:
            ax.text(0.5, 0.5, "…", ha="center", va="center",
                    fontsize=20, color="#888", transform=ax.transAxes)

    if not show_dots:
        # ≤5 images — use slots 1,2,4,6,7
        for slot, lc in enumerate([1, 2, 4, 6, 7]):
            idx = head_idx[slot] if slot < len(head_idx) else None
            _img(lc, idx);  _txt(lc, idx)
        _dots_img(3, False);  _dots_img(5, False)
        _dots_txt(3, False);  _dots_txt(5, False)
    else:
        _img(1, head_idx[0] if head_idx else None)
        _img(2, head_idx[1] if len(head_idx) > 1 else None)
        _dots_img(3, True)
        _img(4, mid_idx)
        _dots_img(5, True)
        _img(6, tail_idx[0] if tail_idx else None)
        _img(7, tail_idx[1] if len(tail_idx) > 1 else None)

        _txt(1, head_idx[0] if head_idx else None)
        _txt(2, head_idx[1] if len(head_idx) > 1 else None)
        _dots_txt(3, True)
        _txt(4, mid_idx)
        _dots_txt(5, True)
        _txt(6, tail_idx[0] if tail_idx else None)
        _txt(7, tail_idx[1] if len(tail_idx) > 1 else None)


# ── Figure builder ────────────────────────────────────────────────────────────

def make_page(experiment: str, instance: str, model_pairs: list[str]) -> plt.Figure:
    n_models   = len(model_pairs)
    row_height = IMG_ROW_HEIGHT + TXT_ROW_HEIGHT
    fig_height = row_height * n_models

    fig = plt.figure(figsize=(FIG_WIDTH, fig_height), facecolor="white")

    # Outer grid: all rows fill full width
    outer = gridspec.GridSpec(
        1, 1, figure=fig,
        left=0.01, right=0.995,
        top=0.98, bottom=0.01,
    )

    # ── Top-right inset: target image ────────────────────────────────────────
    inset_w = 0.16
    inset_h = inset_w * (FIG_WIDTH / fig_height)
    inset_l = 0.995 - inset_w
    inset_b = 0.98  - inset_h

    ax_orig = fig.add_axes([inset_l, inset_b, inset_w, inset_h])
    orig_img = None
    for mp in model_pairs:
        p = get_original_image(mp, experiment, instance)
        if p:
            orig_img = load_image(p)
            break
    if orig_img is not None:
        ax_orig.imshow(orig_img, interpolation="lanczos")
    else:
        ax_orig.text(0.5, 0.5, "no image", ha="center", va="center",
                     transform=ax_orig.transAxes, color="gray")
    page_label = format_page_label(experiment, instance)
    ax_orig.set_title(f"Target  |  {page_label}", fontsize=13, fontweight="bold", pad=5)
    for spine in ax_orig.spines.values():
        spine.set_edgecolor("#aaaaaa"); spine.set_linewidth(0.8); spine.set_visible(True)
    ax_orig.set_xticks([]); ax_orig.set_yticks([])

    # ── Row grid: one row per model pair ─────────────────────────────────────
    row_gs = outer[0, 0].subgridspec(n_models, 1, hspace=0.0)

    # Column layout: label | h1 | h2 | dots | mid | dots | t1 | t2
    img_w = 4.0;  label_w = 1.1;  dots_w = 0.45
    mp_cols = [label_w, img_w, img_w, dots_w, img_w, dots_w, img_w, img_w]   # 8 cols

    img_frac = IMG_ROW_HEIGHT / row_height
    txt_frac = TXT_ROW_HEIGHT / row_height

    for row_idx, model_pair in enumerate(model_pairs):
        band_gs = row_gs[row_idx].subgridspec(
            2, 1, height_ratios=[img_frac, txt_frac], hspace=0.04)
        img_gs = band_gs[0].subgridspec(1, len(mp_cols), width_ratios=mp_cols, wspace=0.03)
        txt_gs = band_gs[1].subgridspec(1, len(mp_cols), width_ratios=mp_cols, wspace=0.03)

        _place_mp_row(fig, img_gs, txt_gs, 0, model_pair, experiment, instance)

    return fig


# ── Main ──────────────────────────────────────────────────────────────────────

def main() -> None:
    import argparse
    parser = argparse.ArgumentParser(
        description="Compact PDFs with description text below each turn image."
    )
    parser.add_argument("--force", action="store_true", default=False)
    parser.add_argument("--only", nargs="*", metavar="KEYWORD")
    args = parser.parse_args()

    model_pairs = get_model_pairs()
    if not model_pairs:
        print("No model pair folders found in", RESULTS_DIR); return
    print(f"Model pairs ({len(model_pairs)}):")
    for mp in model_pairs:
        print(f"  {mp}  →  {shorten_model_name(mp)}")

    experiments = get_experiments(model_pairs[0])
    if not experiments:
        print("No experiments found."); return
    print(f"\nExperiments ({len(experiments)})\n")

    total_saved = total_skipped = 0

    for experiment in experiments:
        if args.only and not any(kw in experiment for kw in args.only):
            continue

        exp_short  = experiment_to_short(experiment)
        exp_outdir = OUTPUT_DIR / exp_short
        exp_outdir.mkdir(parents=True, exist_ok=True)

        instance_set: set[str] = set()
        for mp in model_pairs:
            instance_set.update(get_instances(mp, experiment))
        instances = sorted(instance_set)

        print(f"[{exp_short}]  {len(instances)} instances")

        for instance in instances:
            pdf_path = exp_outdir / f"{instance}.pdf"
            if not args.force and pdf_path.exists():
                total_skipped += 1
                continue

            fig = make_page(experiment, instance, model_pairs)
            with PdfPages(str(pdf_path)) as pdf:
                pdf.savefig(fig, bbox_inches="tight", dpi=SAVE_DPI)
            plt.close(fig)

            total_saved += 1
            print(f"  {instance}.pdf  ✓")

    print(f"\nDone — {total_saved} saved, {total_skipped} skipped.")
    print(f"Output root: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
