#!/usr/bin/env python3
"""
Token-budget comparison PDFs for gpt-5.2-t1.0--gpt-image-1.5-t1.0.

Three rows per PDF (one per token budget: 10 / 50 / 200), each showing
the compact turn layout (turn1 | turn2 | … | mid | … | last2) with the
Player-1→GM description text below each image.

Data sources
  10-token : <repo>/limited_tokens_new_results/updated/results_10/<MODEL>/
             multimodal_image_reconstruction/<exp>_10/<instance>/
  50-token : <repo>/limited_tokens_new_results/updated/results_50/<MODEL>/
             multimodal_image_reconstruction/<exp>_50/<instance>/
 200-token : <repo>/multimodal_image_reconstruction/results/<MODEL>/
             multimodal_image_reconstruction/<exp>/<instance>/

Outputs:  <repo>/generated_images_token_comparison/<experiment_short>/<instance>.pdf
Script:   <repo>/scripts/generate_token_comparison_pdfs.py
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
SCRIPT_DIR = Path(__file__).resolve().parent
REPO_DIR   = SCRIPT_DIR.parent

MODEL_PAIR = "gpt-5.2-t1.0--gpt-image-1.5-t1.0"

TOKEN_CONFIGS = [
    {
        "budget":       10,
        "results_dir":  REPO_DIR / "limited_tokens_new_results" / "updated"
                        / "results_10" / MODEL_PAIR / "multimodal_image_reconstruction",
        "exp_suffix":   "_10",
        "label":        "10 tokens",
        "title_fs":     18,   # "Turn N" label fontsize
        "text_fs":      13,   # description text fontsize
    },
    {
        "budget":       50,
        "results_dir":  REPO_DIR / "limited_tokens_new_results" / "updated"
                        / "results_50" / MODEL_PAIR / "multimodal_image_reconstruction",
        "exp_suffix":   "_50",
        "label":        "50 tokens",
        "title_fs":     18,
        "text_fs":      13,
    },
    {
        "budget":       200,
        "results_dir":  REPO_DIR / "multimodal_image_reconstruction" / "results"
                        / MODEL_PAIR / "multimodal_image_reconstruction",
        "exp_suffix":   "",
        "label":        "200 tokens",
        "title_fs":     15,   # original sizes for 200-token row
        "text_fs":      11,
    },
]

# Base experiment names come from the 200-token config (no suffix)
BASE_RESULTS_DIR = TOKEN_CONFIGS[2]["results_dir"]

OUTPUT_DIR = REPO_DIR / "generated_images_token_comparison"
OUTPUT_DIR.mkdir(exist_ok=True)

# ── Layout constants ──────────────────────────────────────────────────────────
FIG_WIDTH      = 38
IMG_ROW_HEIGHT = 4.5
TXT_ROW_HEIGHT = 5.5
SAVE_DPI       = 150
LABEL_BG       = "#e8e8e8"
TEXT_WRAP_COLS = 55

# ── Helpers ───────────────────────────────────────────────────────────────────

def get_base_experiments() -> list[str]:
    """Return experiment names from the 200-token (default) results."""
    return sorted(p.name for p in BASE_RESULTS_DIR.iterdir() if p.is_dir()) \
        if BASE_RESULTS_DIR.exists() else []

def get_instances(experiment_base: str) -> list[str]:
    """Instance names from the 200-token results for a given base experiment."""
    d = BASE_RESULTS_DIR / experiment_base
    return sorted(
        p.name for p in d.iterdir()
        if p.is_dir() and p.name.startswith("instance_")
    ) if d.exists() else []

def get_generated_images(cfg: dict, experiment_base: str, instance: str) -> list[Path]:
    exp_name = experiment_base + cfg["exp_suffix"]
    d = cfg["results_dir"] / exp_name / instance / "generated_images"
    if not d.exists():
        return []
    return sorted(d.glob("*.png"), key=lambda p: int(p.stem))

def get_original_image(experiment_base: str, instance: str) -> Path | None:
    """Original image — taken from 200-token results."""
    base = BASE_RESULTS_DIR / experiment_base / instance
    for ext in ("original.jpeg", "original.jpg", "original.png"):
        p = base / ext
        if p.exists():
            return p
    return None

def get_description(cfg: dict, experiment_base: str, instance: str,
                    turn_idx: int) -> str:
    exp_name = experiment_base + cfg["exp_suffix"]
    path = cfg["results_dir"] / exp_name / instance / "interactions.json"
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
                    content = re.sub(r"</?DESCRIPTION>", "", content,
                                     flags=re.IGNORECASE).strip()
                    return content
    except Exception:
        pass
    return ""

def experiment_to_short(experiment_base: str) -> str:
    return re.sub(r"_short_no_thought$", "", experiment_base,
                  flags=re.IGNORECASE).lower()

def format_page_label(experiment_base: str, instance: str) -> str:
    name = re.sub(r"_\d+_short_no_thought$", "", experiment_base,
                  flags=re.IGNORECASE)
    parts = name.rsplit("_", 1)
    exp_label = " · ".join(parts) if len(parts) == 2 else name
    inst_num  = int(instance.split("_")[-1]) + 1
    return f"{exp_label} · instance #{inst_num}"

def load_image(path: Path) -> np.ndarray | None:
    try:
        return np.array(Image.open(path).convert("RGB"))
    except Exception:
        return None

def select_indices_4(n: int) -> tuple[list[int | None], bool]:
    """
    Return (slots, show_dots) where slots is exactly 4 entries (or None for empty).
    Layout: col1=beginning | dots | col2=early-mid | col3=late-mid | dots | col4=last
      n == 0          → all None, no dots
      n <= 4          → fill slots 0..n-1, rest None, no dots
      n >  4          → [0, n//3, 2*n//3, n-1], show dots
    """
    if n == 0:
        return [None, None, None, None], False
    if n <= 4:
        slots = list(range(n)) + [None] * (4 - n)
        return slots, False
    return [0, n // 3, 2 * n // 3, n - 1], True

# ── Per-row placement ─────────────────────────────────────────────────────────
# Column layout (7 cols): label | img | dots | img | img | dots | img
#   0=label  1=slot_A  2=dots  3=slot_B  4=slot_C  5=dots  6=slot_D

def _place_token_row(fig, img_gs, txt_gs,
                     cfg: dict, experiment_base: str, instance: str) -> None:
    """Populate one token-budget row's image + text columns."""

    # Label
    ax_lbl = fig.add_subplot(img_gs[0, 0])
    ax_lbl.set_facecolor(LABEL_BG)
    ax_lbl.text(0.5, 0.5, cfg["label"], ha="center", va="center",
                fontsize=17, fontweight="bold", transform=ax_lbl.transAxes)
    ax_lbl.axis("off")
    fig.add_subplot(txt_gs[0, 0]).axis("off")

    gen_imgs           = get_generated_images(cfg, experiment_base, instance)
    slots, show_dots   = select_indices_4(len(gen_imgs))
    # slots[0..3] map to image cols [1, 3, 4, 6]
    IMG_COLS  = [1, 3, 4, 6]
    DOTS_COLS = [2, 5]

    title_fs = cfg.get("title_fs", 15)
    text_fs  = cfg.get("text_fs",  11)

    def _img(col: int, file_idx: int | None) -> None:
        ax = fig.add_subplot(img_gs[0, col])
        ax.axis("off")
        if file_idx is not None and file_idx < len(gen_imgs):
            img = load_image(gen_imgs[file_idx])
            if img is not None:
                ax.imshow(img, interpolation="lanczos")
                ax.set_title(f"Turn {file_idx + 1}", fontsize=title_fs, pad=3,
                             color="#333", fontweight="bold")
        else:
            ax.set_facecolor("#f5f5f5")

    def _dots(img_col: int, txt_col: int, visible: bool) -> None:
        for gs, col in [(img_gs, img_col), (txt_gs, txt_col)]:
            ax = fig.add_subplot(gs[0, col])
            ax.axis("off")
            if visible:
                ax.text(0.5, 0.5, "…", ha="center", va="center",
                        fontsize=26, color="#888", transform=ax.transAxes)

    def _txt(col: int, file_idx: int | None) -> None:
        ax = fig.add_subplot(txt_gs[0, col])
        ax.axis("off")
        if file_idx is not None and file_idx < len(gen_imgs):
            desc = get_description(cfg, experiment_base, instance, file_idx)
            if desc:
                wrapped = textwrap.fill(desc, width=TEXT_WRAP_COLS)
                ax.text(0.5, 1.0, wrapped,
                        ha="center", va="top",
                        fontsize=text_fs, linespacing=1.4,
                        transform=ax.transAxes,
                        wrap=False, clip_on=False)

    for slot_i, (img_col, file_idx) in enumerate(zip(IMG_COLS, slots)):
        _img(img_col, file_idx)
        _txt(img_col, file_idx)

    _dots(2, 2, show_dots)
    _dots(5, 5, show_dots)

# ── Figure builder ────────────────────────────────────────────────────────────

def make_page(experiment_base: str, instance: str) -> plt.Figure:
    n_rows     = len(TOKEN_CONFIGS)
    row_height = IMG_ROW_HEIGHT + TXT_ROW_HEIGHT
    fig_height = row_height * n_rows

    fig = plt.figure(figsize=(FIG_WIDTH, fig_height), facecolor="white")

    outer = gridspec.GridSpec(
        1, 1, figure=fig,
        left=0.01, right=0.81,   # leave right 19% clear for target image inset
        top=0.93, bottom=0.01,  # push first row (10 tokens) slightly lower
    )

    # ── Top-right inset: target image ────────────────────────────────────────
    inset_w = 0.16
    inset_h = inset_w * (FIG_WIDTH / fig_height)
    ax_orig = fig.add_axes([0.995 - inset_w, 0.98 - inset_h, inset_w, inset_h])
    orig_p  = get_original_image(experiment_base, instance)
    if orig_p:
        ax_orig.imshow(load_image(orig_p), interpolation="lanczos")
    else:
        ax_orig.text(0.5, 0.5, "no image", ha="center", va="center",
                     transform=ax_orig.transAxes, color="gray")
    page_label = format_page_label(experiment_base, instance)
    ax_orig.set_title(f"Target  |  {page_label}", fontsize=13, fontweight="bold", pad=5)
    for spine in ax_orig.spines.values():
        spine.set_edgecolor("#aaaaaa"); spine.set_linewidth(0.8); spine.set_visible(True)
    ax_orig.set_xticks([]); ax_orig.set_yticks([])

    # ── Row grid ─────────────────────────────────────────────────────────────
    row_gs  = outer[0, 0].subgridspec(n_rows, 1, hspace=0.0)
    # 7-col layout: label | imgA | dots | imgB | imgC | dots | imgD  (max 4 images)
    img_w   = 4.0;  label_w = 1.1;  dots_w = 0.45
    mp_cols = [label_w, img_w, dots_w, img_w, img_w, dots_w, img_w]
    img_frac = IMG_ROW_HEIGHT / row_height
    txt_frac = TXT_ROW_HEIGHT / row_height

    for r_idx, cfg in enumerate(TOKEN_CONFIGS):
        band_gs = row_gs[r_idx].subgridspec(
            2, 1, height_ratios=[img_frac, txt_frac], hspace=0.0)
        img_gs = band_gs[0].subgridspec(1, len(mp_cols), width_ratios=mp_cols, wspace=0.01)
        txt_gs = band_gs[1].subgridspec(1, len(mp_cols), width_ratios=mp_cols, wspace=0.01)
        _place_token_row(fig, img_gs, txt_gs, cfg, experiment_base, instance)

    return fig

# ── Main ──────────────────────────────────────────────────────────────────────

def main() -> None:
    import argparse
    parser = argparse.ArgumentParser(
        description="Token-budget comparison PDFs for gpt-5.2--gpt-image-1.5."
    )
    parser.add_argument("--force", action="store_true", default=False)
    parser.add_argument("--only", nargs="*", metavar="KEYWORD")
    args = parser.parse_args()

    experiments = get_base_experiments()
    if not experiments:
        print("No experiments found in", BASE_RESULTS_DIR); return
    print(f"Experiments ({len(experiments)})")

    total_saved = total_skipped = 0

    for experiment_base in experiments:
        if args.only and not any(kw in experiment_base for kw in args.only):
            continue

        exp_short  = experiment_to_short(experiment_base)
        exp_outdir = OUTPUT_DIR / exp_short
        exp_outdir.mkdir(parents=True, exist_ok=True)

        instances = get_instances(experiment_base)
        print(f"[{exp_short}]  {len(instances)} instances")

        for instance in instances:
            pdf_path = exp_outdir / f"{instance}.pdf"
            if not args.force and pdf_path.exists():
                total_skipped += 1
                continue

            fig = make_page(experiment_base, instance)
            with PdfPages(str(pdf_path)) as pdf:
                pdf.savefig(fig, bbox_inches="tight", dpi=SAVE_DPI)
            plt.close(fig)

            total_saved += 1
            print(f"  {instance}.pdf  ✓")

    print(f"\nDone — {total_saved} saved, {total_skipped} skipped.")
    print(f"Output root: {OUTPUT_DIR}")

if __name__ == "__main__":
    main()
