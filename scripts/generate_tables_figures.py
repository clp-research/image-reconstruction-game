#!/usr/bin/env python3
"""
generate_tables_figures.py

Loads all *_image_similarity.json files from the results folder tree,
builds a tidy long-format DataFrame, then writes:

    LaTeX tables  →  tables-figures/table_*.tex
    Figure PDFs   →  tables-figures/fig_*.pdf

Outputs produced:
    fig_02_bland_altman.pdf
    fig_08_trajectory_heatmap.pdf
    fig_14_main_effects.pdf
    fig_20_turn1_final_delta.pdf
    fig_28_triplet_preferred_by_pair.pdf
    fig_31_convergence_outcome_all_judges.pdf
    fig_32_language_radar.pdf
    fig_34_language_turn_progression.pdf
    fig_40_language_top_keywords.pdf
    table_human_calibration.tex
    table_human_iaa.tex
    table_judge_calibration.tex
    table_scores_by_category.tex

Usage:
    python generate_tables_figures.py [--results-root PATH] [--output-dir PATH]

Requires: pandas, matplotlib, seaborn, scipy, numpy
    pip install pandas matplotlib seaborn scipy numpy --break-system-packages
"""

import argparse
import json
import os
import re
import warnings
from itertools import combinations
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats

warnings.filterwarnings("ignore")

# ── constants ──────────────────────────────────────────────────────────────────

JUDGE_COLORS  = {"GPT": "#4C72B0", "Claude": "#DD8452", "Qwen3": "#8172B2", "Human": "#55A868"}
JUDGE_ORDER   = ["GPT", "Claude", "Qwen3", "Human"]
DIFF_PALETTE  = {"easy": "#AEC6E8", "hard": "#3A6DAA"}
THRESHOLD     = 7          # "satisfactory" score for survival-curve analysis

JUDGE_FILES = {
    "GPT":    "gpt_image_similarity.json",
    "Claude": "claude_image_similarity.json",
    "Qwen3":  "qwen_image_similarity.json",
    "Human":  "human_image_similarity.json",
}

TRIPLET_JUDGE_FILES = {
    "GPT":    "gpt_triplet_preference.json",
    "Claude": "claude_triplet_preference.json",
    "Qwen":   "qwen_triplet_preference.json",
}
LIPSIM_FILE   = "lipsim_triplet_similarity.json"

TRIPLET_JUDGE_COLORS = {
    "GPT":    "#4C72B0",
    "Claude": "#DD8452",
    "Qwen":   "#8172B2",
    "LipSim": "#17BECF",
    "Human":  "#C44E52",
}
TRIPLET_JUDGE_ORDER = ["GPT", "Claude", "Qwen", "LipSim", "Human"]


# ── model name normalisation ───────────────────────────────────────────────────

# Rules applied in order; first match wins.
# Each entry is (compiled_regex, replacement_string).
_NORM_RULES = [
    (re.compile(r"^Qwen3-VL-30B.*"),       "Qwen3-VL-30B"),
    (re.compile(r"^gpt-5\.2.*"),            "gpt-5.2"),
    (re.compile(r"^gemini-3\.1.*"),         "gemini-3.1"),
    (re.compile(r"^gpt-image-1\.5.*"),      "gpt-image-1.5"),
]


def normalize_model_name(raw: str) -> str:
    """Return a clean display name for a model component."""
    for pattern, replacement in _NORM_RULES:
        if pattern.match(raw):
            return replacement
    return raw  # fall through unchanged


# ── data loading ───────────────────────────────────────────────────────────────

def parse_model_folder(name: str) -> tuple:
    """'Qwen3--gemini-nano' → ('Qwen3', 'gemini-nano')"""
    parts = name.split("--", 1)
    return (parts[0], parts[1]) if len(parts) == 2 else (name, "unknown")


def parse_experiment(name: str) -> tuple:
    """'Bar_Graph_easy_0_short_no_thought' → ('Bar_Graph', 'easy')"""
    m = re.match(r"^(.+?)_(easy|hard)_.*$", name)
    return (m.group(1), m.group(2)) if m else (name, "unknown")


def load_data(results_root: Path) -> pd.DataFrame:
    """Walk the results tree and return a tidy long-format DataFrame."""
    skip_names = {"tables-figures", "venv", "__pycache__", ".git"}
    records = []

    for model_dir in sorted(results_root.iterdir()):
        if not model_dir.is_dir() or model_dir.name in skip_names:
            continue
        mmi = model_dir / "multimodal_image_reconstruction"
        if not mmi.is_dir():
            continue

        describer, generator = parse_model_folder(model_dir.name)

        for exp_dir in sorted(mmi.iterdir()):
            if not exp_dir.is_dir():
                continue
            category, difficulty = parse_experiment(exp_dir.name)

            for inst_dir in sorted(exp_dir.iterdir()):
                if not inst_dir.is_dir() or not inst_dir.name.startswith("instance_"):
                    continue
                instance_id = int(inst_dir.name.split("_")[1])

                for judge, fname in JUDGE_FILES.items():
                    fpath = inst_dir / fname
                    if not fpath.exists():
                        continue
                    try:
                        with open(fpath) as f:
                            scores = json.load(f)
                    except (json.JSONDecodeError, IOError):
                        continue

                    for img_name, score in scores.items():
                        if score is None:
                            continue
                        stem = Path(img_name).stem
                        if not stem.isdigit():
                            continue
                        records.append({
                            "model_pair":  model_dir.name,
                            "describer":   describer,
                            "generator":   generator,
                            "experiment":  exp_dir.name,
                            "category":    category,
                            "difficulty":  difficulty,
                            "instance_id": instance_id,
                            "turn":        int(stem),
                            "judge":       judge,
                            "score":       float(score),
                        })

    if not records:
        raise ValueError(f"No similarity data found under {results_root}")

    df = pd.DataFrame(records)

    # Normalise display names for describer, generator, and model_pair
    df["describer"]  = df["describer"].map(normalize_model_name)
    df["generator"]  = df["generator"].map(normalize_model_name)
    df["model_pair"] = df["describer"] + "--" + df["generator"]

    return df


def available_judges(df: pd.DataFrame) -> list:
    return [j for j in JUDGE_ORDER if j in df["judge"].unique()]


def available_auto_judges(df: pd.DataFrame) -> list:
    """Like available_judges but excludes Human — for figures that show all
    model pairs, where Human only covers one pair and would create gaps."""
    return [j for j in JUDGE_ORDER if j in df["judge"].unique() and j != "Human"]


def available_auto_triplet_judges(tdf: pd.DataFrame) -> list:
    """Like available_triplet_judges but excludes Human."""
    return [j for j in TRIPLET_JUDGE_ORDER if j in tdf["judge"].unique() and j != "Human"]


def final_turn_df(df: pd.DataFrame) -> pd.DataFrame:
    """Return only the final (highest-turn index) score per instance × judge.

    Used for all summary figures and tables where a single score per episode
    is needed.  Turn-progression, first-vs-last, and delta analyses still
    receive the full multi-turn DataFrame.
    """
    idx = df.groupby(
        ["model_pair", "experiment", "instance_id", "judge"]
    )["turn"].transform("max")
    return df[df["turn"] == idx].copy()


# ── episode metadata loader ────────────────────────────────────────────────────

def load_episode_metadata(results_root: Path) -> pd.DataFrame:
    """Load per-episode metadata (n_turns, end_reason) from interactions.json files.

    Returns a DataFrame with columns:
        model_pair, describer, generator, experiment, category, difficulty,
        instance_id, n_turns, end_reason  ('DONE' | 'turn_limit' | 'aborted' | 'unknown')

    Returns an empty DataFrame if no interactions.json files are found (e.g. after
    running clean_for_hf.py on the results folder).
    """
    skip_names = {"tables-figures", "venv", "__pycache__", ".git"}
    records = []

    for model_dir in sorted(results_root.iterdir()):
        if not model_dir.is_dir() or model_dir.name in skip_names:
            continue
        mmi = model_dir / "multimodal_image_reconstruction"
        if not mmi.is_dir():
            continue

        raw_desc, raw_gen = parse_model_folder(model_dir.name)

        for exp_dir in sorted(mmi.iterdir()):
            if not exp_dir.is_dir():
                continue
            category, difficulty = parse_experiment(exp_dir.name)

            for inst_dir in sorted(exp_dir.iterdir()):
                if not inst_dir.is_dir() or not inst_dir.name.startswith("instance_"):
                    continue
                instance_id = int(inst_dir.name.split("_")[1])

                ipath = inst_dir / "interactions.json"
                if not ipath.exists():
                    continue

                try:
                    with open(ipath) as f:
                        d = json.load(f)
                except Exception:
                    continue

                turns   = d.get("turns", [])
                n_turns = len(turns)

                end_reason = "unknown"
                if turns:
                    last_turn = turns[-1]
                    if last_turn:
                        last_msg = last_turn[-1]
                        action   = last_msg.get("action", {})
                        atype    = action.get("type", "") if isinstance(action, dict) else str(action)
                        if "accurate enough" in atype:
                            end_reason = "DONE"
                        elif "turn limit" in atype:
                            end_reason = "turn_limit"
                        elif "invalid" in atype.lower() or "aborted" in atype.lower():
                            end_reason = "aborted"

                records.append({
                    "model_pair":  normalize_model_name(raw_desc) + "--" + normalize_model_name(raw_gen),
                    "describer":   normalize_model_name(raw_desc),
                    "generator":   normalize_model_name(raw_gen),
                    "experiment":  exp_dir.name,
                    "category":    category,
                    "difficulty":  difficulty,
                    "instance_id": instance_id,
                    "n_turns":     n_turns,
                    "end_reason":  end_reason,
                })

    if not records:
        return pd.DataFrame()
    return pd.DataFrame(records)


def load_episode_metadata_standalone(interactions_root: Path) -> pd.DataFrame:
    """Load per-episode metadata from a standalone interactions folder.

    Expected layout:
        <interactions_root>/<category_difficulty>/<instance_id>.json

    Each JSON has:
        meta.experiment_name  e.g. 'Pie_Graph_easy_0'
        meta.results_folder   e.g. 'gpt-5.2-t1.0--gpt-image-1.5-t1.0'
        turns                 list of turn lists

    The 'experiment' column is reconstructed as
        '{meta.experiment_name}_short_no_thought'
    so it matches the experiment directory names in the results tree.

    Returns the same schema as load_episode_metadata().
    Returns an empty DataFrame if the folder doesn't exist or is empty.
    """
    if not interactions_root.is_dir():
        return pd.DataFrame()

    records = []

    for cat_dir in sorted(interactions_root.iterdir()):
        if not cat_dir.is_dir():
            continue

        for inst_file in sorted(cat_dir.iterdir()):
            if inst_file.suffix != ".json":
                continue
            try:
                instance_id = int(inst_file.stem)
            except ValueError:
                continue

            try:
                with open(inst_file) as f:
                    d = json.load(f)
            except Exception:
                continue

            meta = d.get("meta", {})
            exp_base = meta.get("experiment_name", "")       # e.g. 'Pie_Graph_easy_0'
            results_folder = meta.get("results_folder", "")  # e.g. 'gpt-5.2-t1.0--gpt-image-1.5-t1.0'

            # Reconstruct the full experiment name to match score data
            experiment = exp_base + "_short_no_thought" if exp_base else ""

            # Parse category / difficulty from experiment base name
            category, difficulty = parse_experiment(experiment)

            # Normalise model pair from results_folder  ('A-t1.0--B-t1.0' → 'A--B')
            rf_parts = results_folder.split("--", 1)
            if len(rf_parts) == 2:
                desc_norm = normalize_model_name(rf_parts[0])
                gen_norm  = normalize_model_name(rf_parts[1])
            else:
                desc_norm = normalize_model_name(results_folder)
                gen_norm  = "unknown"
            model_pair = desc_norm + "--" + gen_norm

            turns   = d.get("turns", [])
            n_turns = len(turns)

            # Detect end reason from the last message in the last turn
            end_reason = "unknown"
            if turns:
                last_turn = turns[-1]
                if last_turn:
                    last_msg = last_turn[-1]
                    action   = last_msg.get("action", {})
                    atype    = action.get("type", "") if isinstance(action, dict) else str(action)
                    if "accurate enough" in atype:
                        end_reason = "DONE"
                    elif "turn limit" in atype.lower():
                        end_reason = "turn_limit"
                    elif "invalid" in atype.lower() or "aborted" in atype.lower():
                        end_reason = "aborted"

            records.append({
                "model_pair":  model_pair,
                "describer":   desc_norm,
                "generator":   gen_norm,
                "experiment":  experiment,
                "category":    category,
                "difficulty":  difficulty,
                "instance_id": instance_id,
                "n_turns":     n_turns,
                "end_reason":  end_reason,
            })

    if not records:
        return pd.DataFrame()
    return pd.DataFrame(records)


# ── triplet data loading ───────────────────────────────────────────────────────

def load_triplet_data(results_root: Path) -> pd.DataFrame:
    """Walk the results tree and load all triplet annotation data.

    Returns a long-format DataFrame with one row per (instance × judge).
    Columns:
        model_pair, describer, generator,
        experiment, category, difficulty, instance_id,
        judge, turn0_file, final_file, final_turn,
        preferred_file, final_preferred,
        turn0_distance, final_distance  (NaN for LLM judges)
    """
    skip_names = {"tables-figures", "venv", "__pycache__", ".git"}
    records = []

    for model_dir in sorted(results_root.iterdir()):
        if not model_dir.is_dir() or model_dir.name in skip_names:
            continue
        mmi = model_dir / "multimodal_image_reconstruction"
        if not mmi.is_dir():
            continue

        raw_desc, raw_gen = parse_model_folder(model_dir.name)
        desc_norm = normalize_model_name(raw_desc)
        gen_norm  = normalize_model_name(raw_gen)

        for exp_dir in sorted(mmi.iterdir()):
            if not exp_dir.is_dir():
                continue
            category, difficulty = parse_experiment(exp_dir.name)

            for inst_dir in sorted(exp_dir.iterdir()):
                if not inst_dir.is_dir() or not inst_dir.name.startswith("instance_"):
                    continue
                instance_id = int(inst_dir.name.split("_")[1])

                base = dict(
                    model_pair  = desc_norm + "--" + gen_norm,
                    describer   = desc_norm,
                    generator   = gen_norm,
                    experiment  = exp_dir.name,
                    category    = category,
                    difficulty  = difficulty,
                    instance_id = instance_id,
                )

                # LLM judge preference files
                for judge, fname in TRIPLET_JUDGE_FILES.items():
                    fpath = inst_dir / fname
                    if not fpath.exists():
                        continue
                    try:
                        d = json.loads(fpath.read_text())
                        if d.get("preferred_file") is None:
                            continue
                        stem = Path(d["final_file"]).stem
                        records.append({
                            **base,
                            "judge":           judge,
                            "turn0_file":      d["turn0_file"],
                            "final_file":      d["final_file"],
                            "final_turn":      int(stem) if stem.isdigit() else -1,
                            "preferred_file":  d["preferred_file"],
                            "final_preferred": d["preferred_file"] == d["final_file"],
                            "turn0_distance":  float("nan"),
                            "final_distance":  float("nan"),
                        })
                    except Exception:
                        continue

                # LipSim file
                ls_path = inst_dir / LIPSIM_FILE
                if ls_path.exists():
                    try:
                        d = json.loads(ls_path.read_text())
                        if d.get("preferred_file") is None:
                            continue
                        stem = Path(d["final_file"]).stem
                        records.append({
                            **base,
                            "judge":           "LipSim",
                            "turn0_file":      d["turn0_file"],
                            "final_file":      d["final_file"],
                            "final_turn":      int(stem) if stem.isdigit() else -1,
                            "preferred_file":  d["preferred_file"],
                            "final_preferred": d["preferred_file"] == d["final_file"],
                            "turn0_distance":  float(d.get("turn0_distance", float("nan"))),
                            "final_distance":  float(d.get("final_distance", float("nan"))),
                        })
                    except Exception:
                        continue

    if not records:
        raise ValueError(f"No triplet annotation data found under {results_root}")

    df = pd.DataFrame(records)

    # Drop single-turn episodes: final_turn == 0 means only 0.png was generated
    before = len(df)
    df = df[df["final_turn"] >= 1]
    dropped = before - len(df)
    if dropped:
        print(f"  [triplet] Skipped {dropped} records from single-turn episodes (final_turn < 1)")

    return df


def available_triplet_judges(tdf: pd.DataFrame) -> list:
    return [j for j in TRIPLET_JUDGE_ORDER if j in tdf["judge"].unique()]


def restrict_to_human_pairs(data: pd.DataFrame) -> pd.DataFrame:
    """When Human annotations are present, restrict ALL judges to the model
    pair(s) covered by Human so every cross-judge comparison uses the exact
    same set of instances.  Returns the dataframe unchanged when no Human
    rows exist (i.e. figures that already exclude Human are unaffected)."""
    hp = data[data["judge"] == "Human"]["model_pair"].unique()
    if len(hp) == 0:
        return data
    return data[data["model_pair"].isin(hp)].copy()


# ── human annotation loaders ───────────────────────────────────────────────────

def _parse_simple_experiment(name: str) -> tuple:
    """'Geometry_hard' → ('Geometry', 'hard')"""
    m = re.match(r"^(.+)_(easy|hard)$", name)
    return (m.group(1), m.group(2)) if m else (name, "unknown")


def load_human_pairwise(annotations_dir: Path, ref_df: pd.DataFrame) -> pd.DataFrame:
    """Load pairwise_similarity.jsonl, average across annotators per instance.

    Returns rows in the same schema as load_data() with judge='Human'.
    Experiment names are aligned to the full names in ref_df so the pivot
    in table_judge_calibration can join Human and LLM scores correctly.
    """
    path = annotations_dir / "pairwise_similarity.jsonl"
    if not path.exists():
        print(f"  [INFO] {path} not found — skipping human pairwise annotations")
        return pd.DataFrame()

    ann = pd.DataFrame([json.loads(l) for l in open(path)])

    # Average 3 annotators per instance
    avg = (ann.groupby(["describer", "generator", "experiment", "episode"])["score"]
              .mean().reset_index())

    avg["describer"]   = avg["describer"].map(normalize_model_name)
    avg["generator"]   = avg["generator"].map(normalize_model_name)
    avg["model_pair"]  = avg["describer"] + "--" + avg["generator"]
    avg["instance_id"] = avg["episode"].str.extract(r"_(\d+)$")[0].astype(int)

    cat_diff = avg["experiment"].apply(
        lambda x: pd.Series(_parse_simple_experiment(x), index=["category", "difficulty"])
    )
    avg = pd.concat([avg, cat_diff], axis=1)

    # Look up the full experiment name and final turn from ref_df
    ref = (ref_df.groupby(["model_pair", "category", "difficulty", "instance_id"])
                 .agg(turn=("turn", "max"), experiment=("experiment", "first"))
                 .reset_index())
    avg = avg.merge(ref, on=["model_pair", "category", "difficulty", "instance_id"], how="inner",
                    suffixes=("_base", ""))

    avg["judge"] = "Human"
    return avg[["model_pair", "describer", "generator", "experiment", "category",
                "difficulty", "instance_id", "turn", "judge", "score"]].copy()


def load_human_pairwise_raw(annotations_dir: Path) -> pd.DataFrame:
    """Return raw per-annotator pairwise scores (for inter-annotator figures)."""
    path = annotations_dir / "pairwise_similarity.jsonl"
    if not path.exists():
        return pd.DataFrame()
    return pd.DataFrame([json.loads(l) for l in open(path)])


def load_human_triplet(annotations_dir: Path) -> pd.DataFrame:
    """Load triplet_annotations.jsonl, majority-vote across annotators per instance.

    Deduplicates double-annotations (keep last) before voting.
    Returns rows in the same schema as load_triplet_data() with judge='Human'.
    """
    path = annotations_dir / "triplet_annotations.jsonl"
    if not path.exists():
        print(f"  [INFO] {path} not found — skipping human triplet annotations")
        return pd.DataFrame()

    ann = pd.DataFrame([json.loads(l) for l in open(path)])
    # One annotator double-annotated every instance — keep the later entry
    ann = ann.sort_values("timestamp").drop_duplicates(
        subset=["user_id", "experiment", "instance"], keep="last"
    )
    ann["final_preferred"] = (ann["choice"] == "final")

    maj = (ann.groupby(["describer", "generator", "experiment", "instance"])
              .agg(
                  final_preferred=("final_preferred", lambda x: float(x.mean()) > 0.5),
                  final_turn=("final_turn", "first"),
              ).reset_index())

    maj["describer"]   = maj["describer"].map(normalize_model_name)
    maj["generator"]   = maj["generator"].map(normalize_model_name)
    maj["model_pair"]  = maj["describer"] + "--" + maj["generator"]
    maj["instance_id"] = maj["instance"].str.extract(r"_(\d+)$")[0].astype(int)

    cat_diff = maj["experiment"].apply(
        lambda x: pd.Series(_parse_simple_experiment(x), index=["category", "difficulty"])
    )
    maj = pd.concat([maj, cat_diff], axis=1)

    maj["final_turn"]    = maj["final_turn"].astype(int)
    maj["turn0_file"]    = "0.png"
    maj["final_file"]    = maj["final_turn"].astype(str) + ".png"
    maj["preferred_file"] = maj.apply(
        lambda r: r["final_file"] if r["final_preferred"] else r["turn0_file"], axis=1
    )
    maj["judge"] = "Human"

    return maj[["model_pair", "describer", "generator", "category", "difficulty",
                "instance_id", "judge", "turn0_file", "final_file", "final_turn",
                "preferred_file", "final_preferred"]].copy()


def load_human_triplet_raw(annotations_dir: Path) -> pd.DataFrame:
    """Return raw per-annotator triplet choices, deduplicated (for IAA figures)."""
    path = annotations_dir / "triplet_annotations.jsonl"
    if not path.exists():
        return pd.DataFrame()
    ann = pd.DataFrame([json.loads(l) for l in open(path)])
    ann = ann.sort_values("timestamp").drop_duplicates(
        subset=["user_id", "experiment", "instance"], keep="last"
    )
    return ann


# ── LaTeX helpers ──────────────────────────────────────────────────────────────

def tex_esc(s: str) -> str:
    return str(s).replace("_", r"\_").replace("&", r"\&").replace("%", r"\%").replace("#", r"\#")


def save_tex(tex: str, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        f.write(tex)
    print(f"  ✓  {path.name}")


def booktabs_table(caption: str, label: str, col_spec: str,
                   header_row: str, body_rows: list) -> str:
    """Minimal booktabs table skeleton."""
    lines = [
        r"% Requires \usepackage{booktabs} in preamble",
        r"\begin{table}[ht]",
        r"\centering",
        rf"\caption{{{caption}}}",
        rf"\label{{{label}}}",
        rf"\begin{{tabular}}{{{col_spec}}}",
        r"\toprule",
        header_row + r" \\",
        r"\midrule",
    ]
    lines += [r + r" \\" for r in body_rows]
    lines += [r"\bottomrule", r"\end{tabular}", r"\end{table}"]
    return "\n".join(lines) + "\n"


# ── figure helpers ─────────────────────────────────────────────────────────────

def apply_style():
    sns.set_theme(style="whitegrid", context="paper", font_scale=1.1)
    plt.rcParams.update({
        "font.family":        "serif",
        "savefig.dpi":        150,
        "axes.titlesize":     14,
        "axes.titleweight":   "bold",
        "figure.titlesize":   14,
        "figure.titleweight": "bold",
    })


def save_fig(fig: plt.Figure, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, bbox_inches="tight", dpi=150)
    plt.close(fig)
    print(f"  ✓  {path.name}")


# ── figures ────────────────────────────────────────────────────────────────────

# ── 2. Bland-Altman ───────────────────────────────────────────────────────────

def fig_bland_altman(df: pd.DataFrame, out_dir: Path):
    """Bias/limits-of-agreement for every judge pair."""
    df = restrict_to_human_pairs(df)
    judges = available_judges(df)
    pairs  = list(combinations(judges, 2))
    if not pairs:
        print("  [SKIP] fig_bland_altman: need ≥ 2 judges")
        return

    pivot = df.pivot_table(
        index=["model_pair", "experiment", "instance_id", "turn"],
        columns="judge", values="score",
    ).dropna()

    fig, axes = plt.subplots(1, len(pairs), figsize=(5 * len(pairs), 4.5), squeeze=False)
    for ax, (ja, jb) in zip(axes[0], pairs):
        if ja not in pivot or jb not in pivot:
            ax.set_visible(False); continue
        a, b   = pivot[ja].values, pivot[jb].values
        mean_  = (a + b) / 2
        diff_  = a - b
        md, sd = np.mean(diff_), np.std(diff_)
        ax.scatter(mean_, diff_, alpha=0.2, s=10, color="#4C72B0", rasterized=True)
        for val, ls, lbl in [
            (md,           "-",  f"Mean diff = {md:.2f}"),
            (md + 1.96*sd, "--", f"+1.96 SD = {md+1.96*sd:.2f}"),
            (md - 1.96*sd, "--", f"−1.96 SD = {md-1.96*sd:.2f}"),
        ]:
            ax.axhline(val, color="#DD8452", lw=1.4, linestyle=ls, label=lbl)
        ax.axhline(0, color="black", lw=0.6, alpha=0.4)
        ax.set_xlabel(f"Mean({ja}, {jb})")
        ax.set_ylabel(f"{ja} − {jb}")
        ax.set_title(f"Bland-Altman: {ja} vs {jb}")
        ax.legend(fontsize=7)

    fig.suptitle("Bland-Altman Plots — Systematic Bias Between Judges", fontweight="bold")
    fig.tight_layout()
    save_fig(fig, out_dir / "fig_02_bland_altman.pdf")


# ── 8. Trajectory heatmap (instance × turn) ───────────────────────────────────

def fig_trajectory_heatmap(df: pd.DataFrame, out_dir: Path):
    """Instance × turn score heatmap, one panel per model pair (first available judge).

    All 140 instances shown, grouped and sorted by category → difficulty → instance_id.
    Thin white lines separate easy/hard within a category; thick lines separate categories.
    Y-axis labels (category + difficulty) appear on the leftmost panel only.
    A single colorbar sits on the far right.
    """
    judges      = available_auto_judges(df)
    judge       = judges[0]
    model_pairs = sorted(df["model_pair"].unique())
    n_pairs     = len(model_pairs)

    CAT_ORDER  = ["Bar_Graph", "Functions", "Geometry", "Line_Graph",
                  "Pie_Graph", "Simple_Shapes", "Visual_Genome"]
    DIFF_ORDER = ["easy", "hard"]

    cat_rank  = {c: i for i, c in enumerate(CAT_ORDER)}
    diff_rank = {"easy": 0, "hard": 1}

    fig, axes = plt.subplots(1, n_pairs,
                             figsize=(3.5 * n_pairs + 1.5, 15), squeeze=False)

    for ax_idx, (ax, pair) in enumerate(zip(axes[0], model_pairs)):
        sub = df[(df["model_pair"] == pair) & (df["judge"] == judge)].copy()

        sub["cat_rank"]  = sub["category"].map(cat_rank).fillna(99)
        sub["diff_rank"] = sub["difficulty"].map(diff_rank).fillna(99)
        sub["row_key"]   = (
            sub["category"] + "|" + sub["difficulty"] + "|"
            + sub["instance_id"].astype(str).str.zfill(3)
        )

        pivot = sub.pivot_table(index="row_key", columns="turn",
                                values="score", aggfunc="mean")

        # Sort rows: category → difficulty → instance_id
        meta  = sub[["row_key", "cat_rank", "diff_rank", "instance_id"]]\
                    .drop_duplicates().set_index("row_key")
        pivot = pivot.loc[
            meta.sort_values(["cat_rank", "diff_rank", "instance_id"]).index
        ]

        sns.heatmap(pivot, ax=ax, cmap="YlGnBu", vmin=0, vmax=10,
                    yticklabels=False, xticklabels=True,
                    linewidths=0, cbar=False)
        ax.set_title(pair.replace("--", "\n"), fontsize=13, fontweight="bold")
        ax.set_xlabel("Turn", fontsize=13)
        ax.set_ylabel("")
        ax.tick_params(axis="x", labelsize=12)

        # Build group list for this pair (some cat/diff combos may be absent)
        groups = []   # (cat, diff, count)
        for cat in CAT_ORDER:
            for diff in DIFF_ORDER:
                mask  = (sub["category"] == cat) & (sub["difficulty"] == diff)
                count = sub[mask]["instance_id"].nunique()
                if count > 0:
                    groups.append((cat, diff, count))

        # Draw separators and collect tick positions
        tick_pos    = []
        tick_labels = []
        row         = 0
        prev_cat    = None

        for cat, diff, count in groups:
            if row > 0:
                # thick line between categories, thin between difficulties
                lw = 2.5 if cat != prev_cat else 1.0
                ax.axhline(row, color="white", lw=lw, zorder=5)

            tick_pos.append(row + count / 2)
            tick_labels.append(f"{cat.replace('_', ' ')}\n{diff}")
            row     += count
            prev_cat = cat

        # Y-axis labels on leftmost panel only
        if ax_idx == 0:
            ax.set_yticks(tick_pos)
            ax.set_yticklabels(tick_labels, fontsize=12, fontweight="bold")
        else:
            ax.set_yticks([])

    fig.tight_layout(rect=[0, 0.05, 1, 1])

    # Colorbar in its own axes pinned to the very bottom of the figure,
    # completely outside the heatmap panels
    sm = plt.cm.ScalarMappable(cmap="YlGnBu", norm=plt.Normalize(vmin=0, vmax=10))
    sm.set_array([])
    cbar_ax = fig.add_axes([0.15, 0.01, 0.70, 0.018])
    cbar = fig.colorbar(sm, cax=cbar_ax, orientation="horizontal")
    cbar.set_label("Similarity Score", fontsize=13, labelpad=8)
    cbar.ax.tick_params(labelsize=12)
    save_fig(fig, out_dir / "fig_08_trajectory_heatmap.pdf")


# ── 14. Main effects ──────────────────────────────────────────────────────────

def fig_main_effects(df: pd.DataFrame, out_dir: Path):
    """Single bar chart: mean score for each describer–generator pair, grouped by judge."""
    judges = available_auto_judges(df)
    pairs  = sorted(df["model_pair"].unique())
    grp    = df[df["judge"].isin(judges)]\
               .groupby(["model_pair", "judge"])["score"]\
               .agg(["mean", "sem"]).reset_index()

    x       = np.arange(len(pairs))
    width   = 0.8 / max(len(judges), 1)
    offsets = np.linspace(-(len(judges)-1)/2*width,
                           (len(judges)-1)/2*width, len(judges))

    fig, ax = plt.subplots(figsize=(7, 4.5))

    for off, judge in zip(offsets, judges):
        jdata = grp[grp["judge"] == judge]
        means = [jdata.loc[jdata["model_pair"] == p, "mean"].values[0]
                 if (jdata["model_pair"] == p).any() else np.nan for p in pairs]
        sems  = [jdata.loc[jdata["model_pair"] == p, "sem"].values[0]
                 if (jdata["model_pair"] == p).any() else 0 for p in pairs]
        bars = ax.bar(x + off, means, width * 0.9, yerr=sems, capsize=3,
                      color=JUDGE_COLORS.get(judge, "gray"), label=judge, alpha=0.85)
        for bar, m in zip(bars, means):
            if not np.isnan(m):
                ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.15,
                        f"{m:.2f}", ha="center", va="bottom", fontsize=8)

    ax.set_xticks(x)
    ax.set_xticklabels([p.replace("--", "\n") for p in pairs], fontsize=9)
    ax.set_ylabel("Mean Similarity Score")
    ax.set_ylim(0, 11.5)
    ax.set_title("Average Pairwise Similarity Score by Describer Generator Pair")
    ax.legend(title="Judge")
    ax.axhline(THRESHOLD, color="red", ls="--", lw=0.9, alpha=0.4,
               label=f"Threshold ({THRESHOLD})")
    fig.tight_layout()
    save_fig(fig, out_dir / "fig_14_main_effects.pdf")


# ── B. Turn-0 → final score delta ─────────────────────────────────────────────

def _compute_turn1_final_delta(df: pd.DataFrame) -> pd.DataFrame:
    """delta = final_score − turn-0 score, per instance × judge (multi-turn only)."""
    rows = []
    for (pair, exp, inst, judge), grp in df.groupby(
            ["model_pair", "experiment", "instance_id", "judge"]):
        g = grp.sort_values("turn")
        if len(g) < 2:
            continue
        rows.append({
            "model_pair":  pair,
            "judge":       judge,
            "turn0_score": float(g["score"].iloc[0]),
            "final_score": float(g["score"].iloc[-1]),
            "delta":       float(g["score"].iloc[-1] - g["score"].iloc[0]),
        })
    return pd.DataFrame(rows)


def fig_turn1_final_delta(df: pd.DataFrame, out_dir: Path):
    """Bar chart: mean (final − turn-0) score delta per model pair × judge."""
    ddf = _compute_turn1_final_delta(df)
    if ddf.empty:
        print("  [SKIP] fig_turn1_final_delta: no multi-turn instances")
        return

    judges = available_auto_judges(df)
    pairs  = sorted(ddf["model_pair"].unique())
    grp    = ddf[ddf["judge"].isin(judges)]\
               .groupby(["model_pair", "judge"])["delta"]\
               .agg(["mean", "sem"]).reset_index()

    x       = np.arange(len(pairs))
    width   = 0.8 / max(len(judges), 1)
    offsets = np.linspace(-(len(judges)-1)/2*width, (len(judges)-1)/2*width, len(judges))

    fig, ax = plt.subplots(figsize=(7, 4.5))
    for off, judge in zip(offsets, judges):
        jdata = grp[grp["judge"] == judge]
        means = [jdata.loc[jdata["model_pair"] == p, "mean"].values[0]
                 if (jdata["model_pair"] == p).any() else np.nan for p in pairs]
        sems  = [jdata.loc[jdata["model_pair"] == p, "sem"].values[0]
                 if (jdata["model_pair"] == p).any() else 0 for p in pairs]
        bars = ax.bar(x + off, means, width * 0.9, yerr=sems, capsize=3,
                      color=JUDGE_COLORS.get(judge, "gray"), label=judge, alpha=0.85)
        for bar, m in zip(bars, means):
            if not np.isnan(m):
                y_off = 0.1 if m >= 0 else -0.35
                ax.text(bar.get_x() + bar.get_width() / 2,
                        bar.get_height() + y_off,
                        f"{m:+.2f}", ha="center", va="bottom", fontsize=8)

    ax.axhline(0, color="black", lw=0.8, alpha=0.6)
    ax.set_xticks(x)
    ax.set_xticklabels([p.replace("--", "\n") for p in pairs], fontsize=9,
                       va="top", ma="center")
    ax.tick_params(axis="x", pad=12)
    ax.set_ylabel("Mean Score Δ  (final − turn 0)")
    ax.set_title("Iterative Payoff: Turn-0 → Final Score Delta per Model Pair")
    ax.legend(title="Judge")
    fig.tight_layout()
    save_fig(fig, out_dir / "fig_20_turn1_final_delta.pdf")


# ── 28. % final preferred per model pair × judge ──────────────────────────────

def fig_triplet_preferred_by_pair(tdf: pd.DataFrame, out_dir: Path):
    """Bar chart: % of instances where the final-turn image is preferred over
    turn-0, broken down by model pair (x-axis) and judge (grouped bars).

    Mirrors fig_20 (turn1_final_delta) in structure — one group of bars per
    model pair — but uses the binary triplet-preference signal rather than
    continuous score deltas.  The 50 % red dashed line marks random chance.

    Episode counts (multi-turn only) are shown below each model-pair label
    as "(n=X)".
    """
    judges = available_auto_triplet_judges(tdf)
    if not judges:
        print("  [SKIP] fig_triplet_preferred_by_pair: no triplet judge data")
        return

    pairs = sorted(tdf["model_pair"].unique())
    if not pairs:
        print("  [SKIP] fig_triplet_preferred_by_pair: no model pairs")
        return

    # Episode count per model pair: unique instances across all judges
    ref_judge = judges[0]
    n_episodes: dict[str, int] = {}
    for p in pairs:
        sub = tdf[(tdf["model_pair"] == p) & (tdf["judge"] == ref_judge)]
        if sub.empty:
            sub = tdf[tdf["model_pair"] == p].drop_duplicates(
                subset=["instance_id", "experiment"]
            )
        n_episodes[p] = len(sub)

    grp = (
        tdf[tdf["judge"].isin(judges)]
        .groupby(["model_pair", "judge"])["final_preferred"]
        .agg(["mean", "sem"])
        .reset_index()
    )
    grp["mean"] *= 100
    grp["sem"]  *= 100

    n_pairs = len(pairs)
    width   = 0.8 / max(len(judges), 1)
    offsets = np.linspace(
        -(len(judges) - 1) / 2 * width,
         (len(judges) - 1) / 2 * width,
        len(judges),
    )
    x = np.arange(n_pairs)

    fig_w = max(8, 2.5 * n_pairs)
    fig, ax = plt.subplots(figsize=(fig_w, 5.0))

    for off, judge in zip(offsets, judges):
        jdata = grp[grp["judge"] == judge]
        means = [
            jdata.loc[jdata["model_pair"] == p, "mean"].values[0]
            if (jdata["model_pair"] == p).any() else np.nan
            for p in pairs
        ]
        sems = [
            jdata.loc[jdata["model_pair"] == p, "sem"].values[0]
            if (jdata["model_pair"] == p).any() else 0.0
            for p in pairs
        ]
        bars = ax.bar(
            x + off, means, width * 0.9,
            yerr=sems, capsize=3,
            color=TRIPLET_JUDGE_COLORS.get(judge, "gray"),
            label=judge, alpha=0.85,
        )
        annotate = n_pairs * len(judges) <= 24
        for bar, m, s in zip(bars, means, sems):
            if not np.isnan(m) and annotate:
                ax.text(
                    bar.get_x() + bar.get_width() / 2,
                    m + s + 1.5,
                    f"{m:.0f}%",
                    ha="center", va="bottom", fontsize=12,
                )

    ax.axhline(50, color="red", ls="--", lw=1.2, alpha=0.7, label="Chance (50 %)")
    ax.set_ylim(0, 108)
    ax.set_xticks(x)

    tick_labels = [
        p.replace("--", "\n") + f"\n(n={n_episodes[p]})"
        for p in pairs
    ]
    ax.set_xticklabels(tick_labels, fontsize=13, va="top", ma="center")
    ax.tick_params(axis="x", pad=16)

    ax.set_ylabel("% final-turn image preferred", fontsize=13)
    ax.tick_params(axis="y", labelsize=12)
    ax.set_title(
        "Triplet Preference by Model Pair",
        fontweight="bold", fontsize=14,
    )
    ax.legend(title="Judge", fontsize=11, title_fontsize=11, loc="upper right")
    fig.tight_layout()
    save_fig(fig, out_dir / "fig_28_triplet_preferred_by_pair.pdf")


# ── E. Convergence & DONE-signal figure ──────────────────────────────────────

def fig_convergence_and_done(
        df: pd.DataFrame,
        meta_df: pd.DataFrame,
        out_dir: Path,
        judge_filter: str | None = None,
):
    """Stacked bar: % episodes Improved / Stable / Regressed / No Refinement
    (final vs. turn-0) per model pair, for the selected judge(s).

    Parameters
    ----------
    judge_filter : None | str
        When None all available LLM judges are used (pooled).
        When a judge name string (e.g. 'GPT'), only that judge is used.
        The output filename encodes the filter: 'all_judges', 'GPT', etc.
    """
    all_judges = available_auto_judges(df)
    if judge_filter is not None:
        judges = [judge_filter] if judge_filter in all_judges else all_judges
    else:
        judges = all_judges

    suffix = judge_filter if judge_filter is not None else "all_judges"

    pairs    = sorted(df["model_pair"].unique())

    OUTCOME_COLORS = {
        "Improved":       "#2ca02c",
        "Stable":         "#aec7e8",
        "Regressed":      "#d62728",
        "No Refinement":  "#c7c7c7",
    }

    # ── per-instance statistics ──────────────────────────────────────────────
    inst_stats = []
    for (pair, judge, exp, inst), grp in df.groupby(
            ["model_pair", "judge", "experiment", "instance_id"]):
        if judge not in judges:
            continue
        grp = grp.sort_values("turn")
        turns  = list(grp["turn"])
        scores = list(grp["score"])
        t0     = scores[0]
        if len(scores) < 2:
            inst_stats.append({
                "model_pair":  pair,
                "judge":       judge,
                "experiment":  exp,
                "instance_id": inst,
                "n_turns":     1,
                "t0":          t0,
                "final":       t0,
                "delta":       0.0,
                "peak_turn":   turns[0],
                "final_turn":  turns[0],
                "outcome":     "No Refinement",
                "over_corr":   False,
                "multi_turn":  False,
            })
            continue
        final  = scores[-1]
        peak   = max(scores)
        pt     = turns[scores.index(peak)]
        delta  = final - t0
        inst_stats.append({
            "model_pair":  pair,
            "judge":       judge,
            "experiment":  exp,
            "instance_id": inst,
            "n_turns":     len(turns),
            "t0":          t0,
            "final":       final,
            "delta":       delta,
            "peak_turn":   pt,
            "final_turn":  turns[-1],
            "outcome":     "Improved" if delta > 0 else ("Stable" if delta == 0 else "Regressed"),
            "over_corr":   peak > final and pt < turns[-1],
            "multi_turn":  True,
        })
    inst_df = pd.DataFrame(inst_stats)

    # ── convergence outcome distribution ────────────────────────────────────
    outcome_order = ["Improved", "Stable", "Regressed", "No Refinement"]
    pair_outcomes = (
        inst_df.groupby(["model_pair", "outcome"])["instance_id"]
        .count()
        .unstack(fill_value=0)
    )
    for col in outcome_order:
        if col not in pair_outcomes.columns:
            pair_outcomes[col] = 0
    pair_outcomes = pair_outcomes[outcome_order]
    pair_pct = pair_outcomes.div(pair_outcomes.sum(axis=1), axis=0) * 100

    fig, ax_out = plt.subplots(figsize=(7, 4.5))

    x    = np.arange(len(pairs))
    w    = 0.55
    bottoms = np.zeros(len(pairs))
    for outcome in outcome_order:
        vals = [pair_pct.loc[p, outcome] if p in pair_pct.index else 0 for p in pairs]
        bars = ax_out.bar(x, vals, w, bottom=bottoms,
                          color=OUTCOME_COLORS[outcome], label=outcome, alpha=0.88)
        for bar, v, bot in zip(bars, vals, bottoms):
            if v >= 6:
                ax_out.text(bar.get_x() + bar.get_width() / 2,
                            bot + v / 2,
                            f"{v:.0f}%",
                            ha="center", va="center",
                            fontsize=11, color="white", fontweight="bold")
        bottoms = bottoms + np.array(vals)

    judge_label = (
        f"Judge: {judge_filter}" if judge_filter is not None
        else "All judges (pooled)"
    )
    ax_out.set_xticks(x)
    ax_out.set_xticklabels([p.replace("--", "\n") for p in pairs], fontsize=11)
    ax_out.set_ylabel("Episodes (%)", fontsize=13)
    ax_out.set_ylim(0, 108)
    ax_out.set_title(
        f"Convergence Outcome ($\\Delta$ = final $-$ baseline)  —  {judge_label}",
        fontsize=12, fontweight="bold",
    )
    ax_out.legend(fontsize=11, loc="upper right")
    ax_out.tick_params(labelsize=11)

    fig.tight_layout()
    save_fig(fig, out_dir / f"fig_31_convergence_outcome_{suffix}.pdf")


# ── language analysis ─────────────────────────────────────────────────────────

LANG_CAT_ORDER = [
    "POSITION_SPATIAL", "ADD_REMOVE", "COLOR", "SIZE_SCALE",
    "STYLE_RENDERING", "LABEL_TEXT_ANNOTATION", "SHAPE_GEOMETRY",
    "RELATIVE_COMPARISON", "NUMERIC_PRECISE", "POSITIVE_ACKNOWLEDGMENT",
]
LANG_CAT_SHORT = {
    "POSITION_SPATIAL":       "Position",
    "ADD_REMOVE":             "Add/Remove",
    "COLOR":                  "Color",
    "SIZE_SCALE":             "Size/Scale",
    "STYLE_RENDERING":        "Style",
    "LABEL_TEXT_ANNOTATION":  "Label/Text",
    "SHAPE_GEOMETRY":         "Shape",
    "RELATIVE_COMPARISON":    "Comparison",
    "NUMERIC_PRECISE":        "Numeric",
    "POSITIVE_ACKNOWLEDGMENT":"Positive Ack.",
}


def load_language_data(results_root: Path):
    """Load all language_generation_output.json files.

    Returns (lang_df, inst_df, corr_turns_df):
      lang_df       — one row per (instance × correction_turn × lang_category)
      inst_df       — one row per instance with summary stats
      corr_turns_df — one row per (instance × correction_turn_with_content)
    """
    skip_names = {"tables-figures", "venv", "__pycache__", ".git"}
    lang_records, inst_records, ct_records = [], [], []

    for model_dir in sorted(results_root.iterdir()):
        if not model_dir.is_dir() or model_dir.name in skip_names:
            continue
        mmi = model_dir / "multimodal_image_reconstruction"
        if not mmi.is_dir():
            continue

        raw_desc, raw_gen = parse_model_folder(model_dir.name)
        desc_norm = normalize_model_name(raw_desc)
        gen_norm  = normalize_model_name(raw_gen)
        model_pair = desc_norm + "--" + gen_norm

        for exp_dir in sorted(mmi.iterdir()):
            if not exp_dir.is_dir():
                continue
            img_category, difficulty = parse_experiment(exp_dir.name)

            for inst_dir in sorted(exp_dir.iterdir()):
                if not inst_dir.is_dir() or not inst_dir.name.startswith("instance_"):
                    continue
                instance_id = int(inst_dir.name.split("_")[1])

                lang_path = inst_dir / "language_generation_output.json"
                if not lang_path.exists():
                    continue
                try:
                    d = json.loads(lang_path.read_text())
                except Exception:
                    continue

                meta       = d.get("meta", {})
                categories = d.get("categories", {})
                corr_turns = meta.get("correction_turns_with_content", [])

                base = dict(
                    model_pair=model_pair, describer=desc_norm, generator=gen_norm,
                    experiment=exp_dir.name, img_category=img_category,
                    difficulty=difficulty, instance_id=instance_id,
                )

                inst_records.append({
                    **base,
                    "total_turns":      meta.get("total_turns", 0),
                    "n_corr_turns":     len(corr_turns),
                    "has_any_language": len(categories) > 0,
                    "score":            meta.get("score"),
                    "completed":        meta.get("completed"),
                })

                for ct in corr_turns:
                    ct_records.append({**base, "correction_turn": int(ct)})

                for lang_cat, turns_dict in categories.items():
                    for turn_str, keywords in turns_dict.items():
                        lang_records.append({
                            **base,
                            "lang_category":  lang_cat,
                            "correction_turn": int(turn_str),
                            "keywords":        keywords,
                            "n_keywords":      len(keywords),
                        })

    lang_df       = pd.DataFrame(lang_records)       if lang_records  else pd.DataFrame()
    inst_df       = pd.DataFrame(inst_records)       if inst_records  else pd.DataFrame()
    corr_turns_df = pd.DataFrame(ct_records)         if ct_records    else pd.DataFrame()
    return lang_df, inst_df, corr_turns_df


# ── fig 32: category profile radar ────────────────────────────────────────────

def fig_language_radar(lang_df: pd.DataFrame, inst_df: pd.DataFrame, out_dir: Path):
    if lang_df.empty:
        print("  [SKIP] fig_32_language_radar: no language data")
        return

    cats  = [LANG_CAT_SHORT[c] for c in LANG_CAT_ORDER]
    N     = len(cats)
    pairs = sorted(lang_df["model_pair"].unique())
    colors = sns.color_palette("tab10", len(pairs))

    total_corr = inst_df.groupby("model_pair")["n_corr_turns"].sum()
    counts = (lang_df.groupby(["model_pair", "lang_category"])
                     .size().unstack(fill_value=0))
    for c in LANG_CAT_ORDER:
        if c not in counts.columns:
            counts[c] = 0
    counts = counts[LANG_CAT_ORDER]
    rates  = counts.div(total_corr, axis=0).fillna(0)

    angles = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist()
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(7, 7), subplot_kw={"polar": True})
    for (pair, color) in zip(pairs, colors):
        vals = rates.loc[pair].tolist() if pair in rates.index else [0] * N
        vals += vals[:1]
        lbl = pair.replace("--", " /\n")
        ax.plot(angles, vals, "o-", lw=2, color=color, label=lbl)
        ax.fill(angles, vals, alpha=0.08, color=color)

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(cats, size=9)
    ax.set_title("Correction Language Use per Model Pair",
                 fontsize=13, fontweight="bold", pad=18)
    ax.legend(loc="upper right", bbox_to_anchor=(1.35, 1.1), fontsize=9)
    fig.tight_layout()
    save_fig(fig, out_dir / "fig_32_language_radar.pdf")


# ── fig 34: category usage across turns ───────────────────────────────────────

def fig_language_turn_progression(lang_df: pd.DataFrame, corr_turns_df: pd.DataFrame,
                                   out_dir: Path):
    if lang_df.empty or corr_turns_df.empty:
        print("  [SKIP] fig_34_language_turn_progression: no language data")
        return

    pairs   = sorted(lang_df["model_pair"].unique())
    n_pairs = len(pairs)
    ncols   = 2
    nrows   = (n_pairs + 1) // 2
    cat_colors = dict(zip(LANG_CAT_ORDER, sns.color_palette("tab10", 10)))

    fig, axes = plt.subplots(nrows, ncols, figsize=(14, 4 * nrows), squeeze=False)

    for idx, pair in enumerate(pairs):
        ax = axes[idx // ncols][idx % ncols]
        pair_ct = corr_turns_df[corr_turns_df["model_pair"] == pair]
        pair_lang = lang_df[lang_df["model_pair"] == pair]

        # denominator: instances with correction turn T
        denom = pair_ct.groupby("correction_turn")["instance_id"].count()
        max_turn = int(denom.index.max()) if len(denom) else 2

        for lang_cat in LANG_CAT_ORDER:
            cat_data = pair_lang[pair_lang["lang_category"] == lang_cat]
            numer = cat_data.groupby("correction_turn")["instance_id"].count()
            turns = range(2, max_turn + 1)
            fracs = [numer.get(t, 0) / denom.get(t, 1) for t in turns]
            ax.plot(list(turns), fracs, marker="o", markersize=4, lw=1.5,
                    color=cat_colors[lang_cat],
                    label=LANG_CAT_SHORT[lang_cat])

        ax.set_title(pair.replace("--", "\n"), fontsize=10, fontweight="bold")
        ax.set_xlabel("Correction turn", fontsize=9)
        ax.set_ylabel("Fraction of instances", fontsize=9)
        ax.set_ylim(0, 1.05)
        ax.tick_params(labelsize=8)

    # shared legend on last axis
    handles, labels = axes[0][0].get_legend_handles_labels()
    for idx in range(n_pairs, nrows * ncols):
        axes[idx // ncols][idx % ncols].set_visible(False)
    fig.legend(handles, labels, loc="lower right",
               bbox_to_anchor=(0.98, 0.02), fontsize=8, ncol=2,
               title="Category", title_fontsize=9)
    fig.suptitle("Correction Language Category Usage per Turn",
                 fontsize=13, fontweight="bold", y=1.01)
    fig.tight_layout()
    save_fig(fig, out_dir / "fig_34_language_turn_progression.pdf")


# ── fig 40: top keywords per category ─────────────────────────────────────────

def fig_language_top_keywords(lang_df: pd.DataFrame, out_dir: Path):
    if lang_df.empty:
        print("  [SKIP] fig_40_language_top_keywords: no language data")
        return

    pairs        = sorted(lang_df["model_pair"].unique())
    pair_colors  = dict(zip(pairs, sns.color_palette("tab10", len(pairs))))

    ncols = 2
    nrows = (len(LANG_CAT_ORDER) + 1) // 2
    fig, axes = plt.subplots(nrows, ncols, figsize=(16, nrows * 3.2))

    for ax_idx, lang_cat in enumerate(LANG_CAT_ORDER):
        ax  = axes[ax_idx // ncols][ax_idx % ncols]
        sub = lang_df[lang_df["lang_category"] == lang_cat]

        # Explode keywords list and count per model pair
        kw_records = []
        for _, row in sub.iterrows():
            for kw in row["keywords"]:
                kw_records.append({"model_pair": row["model_pair"], "keyword": kw})
        if not kw_records:
            ax.set_visible(False)
            continue

        kw_df  = pd.DataFrame(kw_records)
        top_kw = (kw_df.groupby("keyword").size()
                       .sort_values(ascending=False).head(10).index.tolist())
        kw_df  = kw_df[kw_df["keyword"].isin(top_kw)]
        pivot  = (kw_df.groupby(["keyword", "model_pair"]).size()
                       .unstack(fill_value=0).reindex(top_kw))

        bottom = np.zeros(len(top_kw))
        for pair in pairs:
            if pair in pivot.columns:
                vals = pivot[pair].values.astype(float)
                ax.barh(range(len(top_kw)), vals, left=bottom,
                        color=pair_colors[pair], alpha=0.85,
                        label=pair.replace("--", " / "))
                bottom += vals

        ax.set_yticks(range(len(top_kw)))
        ax.set_yticklabels(top_kw, fontsize=8)
        ax.set_title(LANG_CAT_SHORT[lang_cat], fontsize=10, fontweight="bold")
        ax.tick_params(labelsize=8)
        ax.invert_yaxis()

    handles = [mpatches.Patch(color=pair_colors[p], label=p.replace("--", " / "))
               for p in pairs]
    fig.legend(handles=handles, loc="lower center",
               bbox_to_anchor=(0.5, -0.02), ncol=len(pairs), fontsize=9)
    fig.suptitle("Top 10 Keywords per Correction Language Category",
                 fontsize=13, fontweight="bold")
    fig.tight_layout()
    save_fig(fig, out_dir / "fig_40_language_top_keywords.pdf")


# ── LaTeX tables ───────────────────────────────────────────────────────────────

def _cohen_kappa(a: np.ndarray, b: np.ndarray) -> float:
    """Cohen's κ for two binary (bool/0-1) arrays of equal length."""
    p_o = np.mean(a == b)
    p_e = float(np.mean(a)) * float(np.mean(b)) + \
          (1 - float(np.mean(a))) * (1 - float(np.mean(b)))
    return float("nan") if p_e >= 1.0 else (p_o - p_e) / (1 - p_e)


def table_human_iaa(pw_raw: pd.DataFrame, tr_raw: pd.DataFrame, out_dir: Path):
    """Single compact table summarising human inter-annotator agreement from
    pairwise scores and triplet preference annotations side-by-side.

    Columns: Annotator pair | Task 1 r | Task 1 ρ | Task 2 % agree | Task 2 κ
    One row per annotator pair, then a summary row with mean ± std.
    """
    DASH = "---"

    if pw_raw.empty and tr_raw.empty:
        print("  [SKIP] table_human_iaa: no raw human annotation data")
        return

    # ── pairwise: Pearson r + Spearman ρ per annotator pair ───────────────
    pw_rows: dict[tuple, tuple] = {}
    if not pw_raw.empty:
        users   = sorted(pw_raw["user_id"].unique())
        labels  = {u: chr(65 + i) for i, u in enumerate(users)}
        pw_copy = pw_raw.copy()
        pw_copy["annotator"] = pw_copy["user_id"].map(labels)
        pw_pivot = pw_copy.pivot_table(
            index=["experiment", "episode"],
            columns="annotator", values="score", aggfunc="mean",
        ).dropna()
        annotators = sorted(pw_pivot.columns)
        for a in annotators:
            for b in annotators:
                if a >= b:
                    continue
                x, y = pw_pivot[a].values, pw_pivot[b].values
                r,   _ = stats.pearsonr(x, y)
                rho, _ = stats.spearmanr(x, y)
                pw_rows[(a, b)] = (r, rho)

    # ── triplet: % agree + Cohen's κ per annotator pair ───────────────────
    tr_rows: dict[tuple, tuple] = {}
    if not tr_raw.empty:
        users   = sorted(tr_raw["user_id"].unique())
        labels  = {u: chr(65 + i) for i, u in enumerate(users)}
        tr_copy = tr_raw.copy()
        tr_copy["annotator"]      = tr_copy["user_id"].map(labels)
        tr_copy["final_preferred"] = (tr_copy["choice"] == "final").astype(float)
        tr_pivot = tr_copy.pivot_table(
            index=["experiment", "instance"],
            columns="annotator", values="final_preferred", aggfunc="last",
        ).dropna()
        annotators_t = sorted(tr_pivot.columns)
        for a in annotators_t:
            for b in annotators_t:
                if a >= b:
                    continue
                x, y = tr_pivot[a].values, tr_pivot[b].values
                ag  = float(np.mean(x == y)) * 100
                kap = _cohen_kappa(x, y)
                tr_rows[(a, b)] = (ag, kap)

    all_pairs = sorted(set(pw_rows) | set(tr_rows))
    if not all_pairs:
        print("  [SKIP] table_human_iaa: no annotator pairs found")
        return

    body_rows = []
    r_vals, rho_vals, ag_vals, kap_vals = [], [], [], []
    for (a, b) in all_pairs:
        pair_label = f"{a} vs.~{b}"
        if (a, b) in pw_rows:
            r, rho = pw_rows[(a, b)]
            r_str   = f"{r:.3f}"
            rho_str = f"{rho:.3f}"
            r_vals.append(r); rho_vals.append(rho)
        else:
            r_str = rho_str = DASH
        if (a, b) in tr_rows:
            ag, kap = tr_rows[(a, b)]
            ag_str  = f"{ag:.1f}"
            kap_str = f"{kap:.3f}" if not np.isnan(kap) else DASH
            ag_vals.append(ag); kap_vals.append(kap)
        else:
            ag_str = kap_str = DASH
        body_rows.append(f"{pair_label} & {r_str} & {rho_str} & {ag_str} & {kap_str}")

    # Summary row
    def _fmt_mean(vals):
        return f"{np.mean(vals):.3f}" if vals else DASH
    def _fmt_mean_pct(vals):
        return f"{np.mean(vals):.1f}" if vals else DASH

    body_rows.append(r"\midrule")
    body_rows.append(
        r"\textit{Mean} & "
        + rf"\textit{{{_fmt_mean(r_vals)}}} & "
        + rf"\textit{{{_fmt_mean(rho_vals)}}} & "
        + rf"\textit{{{_fmt_mean_pct(ag_vals)}}} & "
        + rf"\textit{{{_fmt_mean(kap_vals)}}}"
    )

    def data_row(r):
        return r + r" \\"

    n_inst_pw = len(pw_raw[["experiment", "episode"]].drop_duplicates()) if not pw_raw.empty else 0
    n_inst_tr = len(tr_raw[["experiment", "instance"]].drop_duplicates()) if not tr_raw.empty else 0

    lines = [
        r"% Requires \usepackage{booktabs} in preamble",
        r"\begin{table}[ht]",
        r"\centering",
        rf"\caption{{Human inter-annotator agreement (IAA) across both annotation tasks "
        rf"({n_inst_pw} instances for Task~1, {n_inst_tr} for Task~2; "
        rf"gpt-5.2 / gpt-image-1.5 model pair). "
        r"\textbf{Task~1} — Pairwise Similarity: "
        r"Pearson $r$ and Spearman $\rho$ on 1--10 similarity scores. "
        r"\textbf{Task~2} — Triplet Preference: "
        r"pairwise agreement rate (\%) and Cohen's $\kappa$ on binary final-vs-turn-0 choices.}",
        r"\label{tab:human_iaa}",
        r"\footnotesize",
        r"\begin{tabular}{lrrrr}",
        r"\toprule",
        r" & \multicolumn{2}{c}{\textbf{Task 1}} & \multicolumn{2}{c}{\textbf{Task 2}} \\",
        r"\cmidrule(lr){2-3}\cmidrule(lr){4-5}",
        r"Pair & $r$ & $\rho$ & Agree.\ (\%) & $\kappa$ \\",
        r"\midrule",
        *[data_row(r) for r in body_rows],
        r"\bottomrule",
        r"\end{tabular}",
        r"\end{table}",
    ]

    save_tex("\n".join(lines) + "\n", out_dir / "table_human_iaa.tex")


def table_judge_calibration(df: pd.DataFrame, tdf: pd.DataFrame | None, out_dir: Path):
    """Combined judge calibration table structured as two vertical sections:

        Task 1 — Pairwise Similarity
            Columns: Judge A, Judge B, Pearson r, Spearman ρ
            Rows: all LLM–LLM pairs, then each LLM vs Human

        Task 2 — Triplet Preference Annotation
            Columns: Judge A, Judge B, Agree. %, Cohen's κ
            Rows: all LLM–LLM pairs, each LLM vs LipSim

    Table uses 4 columns (l l r r).
    """
    DASH = "---"

    sim_judges = available_judges(df)
    sim_pivot  = df.pivot_table(
        index=["model_pair", "experiment", "instance_id", "turn"],
        columns="judge", values="score",
    )

    def sim_metrics(ja, jb):
        if ja not in sim_pivot.columns or jb not in sim_pivot.columns:
            return DASH, DASH
        sub = sim_pivot[[ja, jb]].dropna()
        if len(sub) < 2:
            return DASH, DASH
        a, b   = sub[ja].values, sub[jb].values
        r,   _ = stats.pearsonr(a, b)
        rho, _ = stats.spearmanr(a, b)
        return f"{r:.2f}", f"{rho:.2f}"

    trip_judges  = available_triplet_judges(tdf) if tdf is not None else []
    SIM_TO_TRIP  = {"Qwen3": "Qwen"}

    if tdf is not None and len(tdf):
        trip_pivot = tdf[tdf["judge"].isin(trip_judges)].pivot_table(
            index=["model_pair", "category", "difficulty", "instance_id"],
            columns="judge", values="final_preferred", aggfunc="first",
        )
    else:
        trip_pivot = pd.DataFrame()

    def trip_metrics(ja, jb):
        ta = SIM_TO_TRIP.get(ja, ja)
        tb = SIM_TO_TRIP.get(jb, jb)
        if trip_pivot.empty or ta not in trip_pivot.columns or tb not in trip_pivot.columns:
            return DASH, DASH
        sub = trip_pivot[[ta, tb]].dropna()
        if len(sub) < 2:
            return DASH, DASH
        a, b  = sub[ta].values.astype(float), sub[tb].values.astype(float)
        agree = float(np.mean(a == b)) * 100
        kappa = _cohen_kappa(a, b)
        return f"{agree:.2f}", (f"{kappa:.2f}" if not np.isnan(kappa) else DASH)

    LLM_SIM  = [j for j in ["GPT", "Claude", "Qwen3"]  if j in sim_judges]
    LLM_TRIP = [j for j in ["GPT", "Claude", "Qwen"]   if j in trip_judges]
    LIPSIM   = "LipSim"

    def llm_pairs(judges):
        return [(a, b) for i, a in enumerate(judges) for b in judges[i+1:]]

    task1_rows = []
    for ja, jb in llm_pairs(LLM_SIM):
        r, rho = sim_metrics(ja, jb)
        task1_rows.append(f"{tex_esc(ja)} & {tex_esc(jb)} & {r} & {rho}")

    task2_rows = []
    for ja, jb in llm_pairs(LLM_TRIP):
        ag, kap = trip_metrics(ja, jb)
        task2_rows.append(f"{tex_esc(ja)} & {tex_esc(jb)} & {ag} & {kap}")
    if LIPSIM in trip_judges:
        for j in LLM_TRIP:
            ag, kap = trip_metrics(j, LIPSIM)
            task2_rows.append(f"{tex_esc(j)} & {tex_esc(LIPSIM)} & {ag} & {kap}")

    def data_row(r):
        return r + r" \\"

    lines = [
        r"% Requires \usepackage{booktabs} in preamble",
        r"\begin{table}[ht]",
        r"\centering",
        r"\caption{Automatic judge calibration across annotation tasks (all model pairs). "
        r"\textbf{Task~1} — Pairwise Similarity: "
        r"Pearson correlation ($r$) and Spearman rank correlation ($\rho$) "
        r"on matched instance--turn pairs. "
        r"\textbf{Task~2} — Triplet Preference: "
        r"pairwise agreement rate (\%) and Cohen's $\kappa$ on "
        r"binary final-vs-turn-0 choices. "
        r"LipSim is treated as an additional perceptual judge.}",
        r"\label{tab:judge_calibration}",
        r"\footnotesize",
        r"\begin{tabular}{llrr}",
        r"\toprule",
        r"\multicolumn{4}{l}{\textbf{Task 1 — Pairwise Similarity}} \\",
        r"Judge A & Judge B & $r$ & $\rho$ \\",
        r"\midrule",
        *[data_row(r) for r in task1_rows],
        r"\midrule",
        r"\multicolumn{4}{l}{\textbf{Task 2 — Triplet Preference}} \\",
        r"Judge A & Judge B & \% & $\kappa$ \\",
        r"\midrule",
        *[data_row(r) for r in task2_rows],
        r"\bottomrule",
        r"\end{tabular}",
        r"\end{table}",
    ]

    save_tex("\n".join(lines) + "\n", out_dir / "table_judge_calibration.tex")


def table_human_calibration(df: pd.DataFrame, tdf: pd.DataFrame | None, out_dir: Path):
    """Separate calibration table comparing Human against automatic judges.

    Restricted to the model pair(s) for which human annotations exist.

    Task 1 — Pairwise Similarity: Human vs each LLM (Pearson r, Spearman ρ).
    Task 2 — Triplet Preference:  Human vs each LLM and vs LipSim (%, κ).
    """
    DASH = "---"

    human_pairs_sim  = df[df["judge"] == "Human"]["model_pair"].unique().tolist()
    human_pairs_trip = (tdf[tdf["judge"] == "Human"]["model_pair"].unique().tolist()
                        if tdf is not None else [])

    df_h  = df[df["model_pair"].isin(human_pairs_sim)]  if human_pairs_sim  else df.iloc[:0]
    tdf_h = (tdf[tdf["model_pair"].isin(human_pairs_trip)]
             if (tdf is not None and human_pairs_trip) else pd.DataFrame())

    sim_judges  = available_judges(df_h)
    trip_judges = available_triplet_judges(tdf_h) if not tdf_h.empty else []

    sim_pivot = df_h.pivot_table(
        index=["model_pair", "experiment", "instance_id", "turn"],
        columns="judge", values="score",
    ) if not df_h.empty else pd.DataFrame()

    def sim_metrics(ja, jb):
        if sim_pivot.empty or ja not in sim_pivot.columns or jb not in sim_pivot.columns:
            return DASH, DASH
        sub = sim_pivot[[ja, jb]].dropna()
        if len(sub) < 2:
            return DASH, DASH
        a, b   = sub[ja].values, sub[jb].values
        r,   _ = stats.pearsonr(a, b)
        rho, _ = stats.spearmanr(a, b)
        return f"{r:.2f}", f"{rho:.2f}"

    SIM_TO_TRIP = {"Qwen3": "Qwen"}
    trip_pivot = (tdf_h[tdf_h["judge"].isin(trip_judges)].pivot_table(
        index=["model_pair", "category", "difficulty", "instance_id"],
        columns="judge", values="final_preferred", aggfunc="first",
    ) if not tdf_h.empty else pd.DataFrame())

    def trip_metrics(ja, jb):
        ta = SIM_TO_TRIP.get(ja, ja)
        tb = SIM_TO_TRIP.get(jb, jb)
        if trip_pivot.empty or ta not in trip_pivot.columns or tb not in trip_pivot.columns:
            return DASH, DASH
        sub = trip_pivot[[ta, tb]].dropna()
        if len(sub) < 2:
            return DASH, DASH
        a, b  = sub[ta].values.astype(float), sub[tb].values.astype(float)
        agree = float(np.mean(a == b)) * 100
        kappa = _cohen_kappa(a, b)
        return f"{agree:.2f}", (f"{kappa:.2f}" if not np.isnan(kappa) else DASH)

    LLM_SIM  = [j for j in ["GPT", "Claude", "Qwen3"]  if j in sim_judges]
    LLM_TRIP = [j for j in ["GPT", "Claude", "Qwen"]   if j in trip_judges]
    LIPSIM   = "LipSim"
    HUMAN    = "Human"

    task1_rows = []
    for j in LLM_SIM:
        r, rho = sim_metrics(HUMAN, j)
        task1_rows.append(f"{tex_esc(HUMAN)} & {tex_esc(j)} & {r} & {rho}")

    task2_rows = []
    for j in LLM_TRIP:
        ag, kap = trip_metrics(HUMAN, j)
        task2_rows.append(f"{tex_esc(HUMAN)} & {tex_esc(j)} & {ag} & {kap}")
    if LIPSIM in trip_judges:
        ag, kap = trip_metrics(HUMAN, LIPSIM)
        task2_rows.append(f"{tex_esc(HUMAN)} & {tex_esc(LIPSIM)} & {ag} & {kap}")

    if not task1_rows and not task2_rows:
        print("  [SKIP] table_human_calibration: no human annotations found")
        return

    pairs_note = ", ".join(
        f"\\textsc{{{p.replace('--', '/')}}}" for p in (human_pairs_sim or human_pairs_trip)
    )

    def data_row(r):
        return r + r" \\"

    lines = [
        r"% Requires \usepackage{booktabs} in preamble",
        r"\begin{table}[ht]",
        r"\centering",
        rf"\caption{{Human vs automatic judge calibration ({pairs_note}). "
        r"\textbf{Task~1} — Pairwise Similarity: "
        r"Pearson correlation ($r$) and Spearman rank correlation ($\rho$). "
        r"\textbf{Task~2} — Triplet Preference: "
        r"agreement rate (\%) and Cohen's $\kappa$ between Human and each LLM judge "
        r"and LipSim perceptual metric.}",
        r"\label{tab:human_calibration}",
        r"\footnotesize",
        r"\begin{tabular}{llrr}",
        r"\toprule",
        r"\multicolumn{4}{l}{\textbf{Task 1 — Pairwise Similarity}} \\",
        r"Judge A & Judge B & $r$ & $\rho$ \\",
        r"\midrule",
        *[data_row(r) for r in task1_rows],
        r"\midrule",
        r"\multicolumn{4}{l}{\textbf{Task 2 — Triplet Preference}} \\",
        r"Judge A & Judge B & \% & $\kappa$ \\",
        r"\midrule",
        *[data_row(r) for r in task2_rows],
        r"\bottomrule",
        r"\end{tabular}",
        r"\end{table}",
    ]

    save_tex("\n".join(lines) + "\n", out_dir / "table_human_calibration.tex")


def table_scores_by_category(df: pd.DataFrame, tdf: pd.DataFrame | None, out_dir: Path):
    """Large table: mean final-turn similarity score per model pair × category ×
    difficulty × judge.

    Columns: GPT, Claude, Qwen3 — mean similarity score (1–10)
             LipSim             — % instances where final turn preferred (triplet)
             Human              — mean similarity score for gpt-5.2/gpt-image-1.5 only; − elsewhere
    """
    DASH = "---"
    CAT_ORDER  = ["Bar_Graph", "Functions", "Geometry", "Line_Graph",
                  "Pie_Graph", "Simple_Shapes", "Visual_Genome"]
    DIFF_ORDER = ["easy", "hard"]

    ft = final_turn_df(df)

    llm_judges  = [j for j in ["GPT", "Claude", "Qwen3"] if j in ft["judge"].unique()]
    human_pairs = ft[ft["judge"] == "Human"]["model_pair"].unique().tolist()
    model_pairs = sorted(ft["model_pair"].unique())

    pw_grp = (
        ft[ft["judge"].isin(llm_judges + ["Human"])]
        .groupby(["model_pair", "category", "difficulty", "judge"])["score"]
        .mean()
    )

    ls_grp = None
    if tdf is not None and "LipSim" in tdf["judge"].unique():
        ls_grp = (
            tdf[tdf["judge"] == "LipSim"]
            .groupby(["model_pair", "category", "difficulty"])["final_preferred"]
            .mean() * 100
        )

    def score_cell(pair, cat, diff, judge):
        key = (pair, cat, diff, judge)
        try:
            return f"{pw_grp[key]:.2f}"
        except KeyError:
            return DASH

    def lipsim_cell(pair, cat, diff):
        if ls_grp is None:
            return DASH
        try:
            return f"{ls_grp[(pair, cat, diff)]:.1f}\\%"
        except KeyError:
            return DASH

    all_cols   = llm_judges + ["LipSim", "Human"]
    n_judge_cols = len(all_cols)

    _pair_shorten_map = {"Qwen3-VL-30B": "Qwen-3"}

    def _shorten_pair(name: str) -> str:
        for k, v in _pair_shorten_map.items():
            name = name.replace(k, v)
        return name

    body_rows = []
    for pair_idx, pair in enumerate(model_pairs):
        if pair_idx > 0:
            body_rows.append(r"\midrule \\")

        valid = [(cat, diff) for cat in CAT_ORDER for diff in DIFF_ORDER
                 if not ft[(ft["model_pair"] == pair) & (ft["category"] == cat)
                            & (ft["difficulty"] == diff)].empty]

        n_valid = len(valid)

        pair_display = _shorten_pair(pair).replace("--", " / ")

        for row_idx, (cat, diff) in enumerate(valid):
            cat_label = cat.replace("_", " ")

            cells = []
            for j in llm_judges:
                cells.append(score_cell(pair, cat, diff, j))
            cells.append(lipsim_cell(pair, cat, diff))
            cells.append(
                score_cell(pair, cat, diff, "Human")
                if pair in human_pairs else "{--}"
            )

            if row_idx == 0:
                pair_cell = (
                    rf"\multirow{{{n_valid}}}{{*}}"
                    rf"{{\textbf{{{tex_esc(pair_display)}}}}}"
                )
            else:
                pair_cell = ""

            body_rows.append(
                pair_cell + " & "
                + tex_esc(cat_label) + " & "
                + diff + " & "
                + " & ".join(cells)
            )

    if not body_rows:
        print("  [SKIP] table_scores_by_category: no data")
        return

    col_spec = "l l l " + "r " * n_judge_cols

    judge_header = " & ".join(
        [r"\textbf{" + tex_esc(j) + r"}" for j in llm_judges]
        + [r"\textbf{LipSim (\%)}", r"\textbf{Human}"]
    )

    lipsim_note = (
        r"LipSim reports \% of instances where the final-turn image was preferred "
        r"over turn-0 (triplet task). "
    ) if ls_grp is not None else ""

    lines = [
        r"% Requires \usepackage{booktabs,multirow} in preamble",
        r"\begin{table*}[ht]",
        r"\centering",
        r"\caption{Mean final-turn similarity score (1--10) per model pair, "
        r"image category, and difficulty level, broken down by judge. "
        + lipsim_note
        + r"Human annotations are available for the gpt-5.2\,/\,gpt-image-1.5 "
        r"pair only; `--' indicates no annotation.}",
        r"\label{tab:scores_by_category}",
        r"\footnotesize",
        r"\setlength{\tabcolsep}{4pt}",
        rf"\begin{{tabular}}{{{col_spec.strip()}}}",
        r"\toprule",
        r"\textbf{Model Pair} & \textbf{Category} & \textbf{Diff.} & "
        + judge_header + r" \\",
        r"\midrule",
    ]
    for r in body_rows:
        if r.startswith(r"\midrule"):
            lines.append(r)
        else:
            lines.append(r + r" \\")
    lines += [
        r"\bottomrule",
        r"\end{tabular}",
        r"\end{table*}",
    ]

    save_tex("\n".join(lines) + "\n", out_dir / "table_scores_by_category.tex")


# ── main ───────────────────────────────────────────────────────────────────────

_SCRIPT_DIR   = Path(__file__).parent
_GAME_DIR     = _SCRIPT_DIR.parent / "multimodal_image_reconstruction"


def parse_args():
    p = argparse.ArgumentParser(description="Generate similarity analysis visualizations.")
    p.add_argument("--results-root", default=None,
                   help="Path to the results folder (default: multimodal_image_reconstruction/results).")
    p.add_argument("--output-dir", default=None,
                   help="Where to save outputs (default: <script_dir>/tables-figures).")
    return p.parse_args()


def main():
    args         = parse_args()
    results_root = Path(args.results_root) if args.results_root else _GAME_DIR / "results"
    out_dir      = Path(args.output_dir)   if args.output_dir   else _GAME_DIR.parent / "tables-figures"
    out_dir.mkdir(parents=True, exist_ok=True)

    apply_style()

    annotations_dir = _GAME_DIR.parent / "human_annotations"

    print(f"Loading data from {results_root} …")
    df = load_data(results_root)

    # ── Merge human pairwise annotations ──────────────────────────────────────
    print("Loading human pairwise annotations …")
    human_pw     = load_human_pairwise(annotations_dir, df)
    human_pw_raw = load_human_pairwise_raw(annotations_dir)
    if not human_pw.empty:
        df = pd.concat([df, human_pw], ignore_index=True)
        print(f"  Added {len(human_pw)} human pairwise rows  "
              f"({human_pw['instance_id'].nunique()} instances, judge='Human')")
    else:
        print("  No human pairwise data found.")

    # fdf = final-turn-only view used for all summary figures/tables
    fdf    = final_turn_df(df)
    judges = available_judges(df)
    print(
        f"  {len(df):,} records  |  judges: {judges}  |  "
        f"model pairs: {df['model_pair'].nunique()}  |  "
        f"instances: {df[['model_pair','experiment','instance_id']].drop_duplicates().shape[0]}  |  "
        f"max turns: {df['turn'].max()}"
    )

    print("Loading episode metadata (interactions.json) …")
    meta_df = load_episode_metadata(results_root)
    if meta_df.empty:
        standalone_interactions = _GAME_DIR / "interactions"
        print(f"  [INFO] No interactions.json found in results tree — "
              f"trying standalone folder: {standalone_interactions}")
        meta_df = load_episode_metadata_standalone(standalone_interactions)
        if meta_df.empty:
            print("  [INFO] No standalone interactions found either — "
                  "convergence figure will use score data only.")
        else:
            end_counts = meta_df["end_reason"].value_counts().to_dict()
            print(f"  Loaded {len(meta_df):,} episodes from standalone folder  |  "
                  f"end reasons: {end_counts}")
    else:
        end_counts = meta_df["end_reason"].value_counts().to_dict()
        print(f"  {len(meta_df):,} episodes  |  end reasons: {end_counts}")

    print(f"Output → {out_dir}\n")

    # ── Figures ───────────────────────────────────────────────────────────────
    print("── Figures ───────────────────────────────────────────────────────────")
    fig_bland_altman(fdf, out_dir)                  # 02 — bias on final scores
    fig_trajectory_heatmap(df, out_dir)             # 08 — needs all turns
    fig_main_effects(fdf, out_dir)                  # 14 — final score main effects
    fig_turn1_final_delta(df, out_dir)              # 20 — needs turn 0 and final
    fig_convergence_and_done(df, meta_df, out_dir, judge_filter=None)  # 31

    # ── Triplet annotation figures ─────────────────────────────────────────
    print("\n── Triplet annotation figures ────────────────────────────────────────")
    print("Loading triplet annotation data …")
    try:
        tdf = load_triplet_data(results_root)

        print("Loading human triplet annotations …")
        human_tr     = load_human_triplet(annotations_dir)
        human_tr_raw = load_human_triplet_raw(annotations_dir)
        if not human_tr.empty:
            tdf = pd.concat([tdf, human_tr], ignore_index=True)
            print(f"  Added {len(human_tr)} human triplet rows  "
                  f"({human_tr['instance_id'].nunique()} instances, judge='Human')")
        else:
            print("  No human triplet data found.")
            human_tr_raw = pd.DataFrame()

        tjudges = available_triplet_judges(tdf)
        print(
            f"  {len(tdf):,} triplet records  |  judges: {tjudges}  |  "
            f"instances: {tdf[['model_pair','category','instance_id']].drop_duplicates().shape[0]}"
        )
        fig_triplet_preferred_by_pair(tdf, out_dir)                    # 28
        table_human_iaa(human_pw_raw, human_tr_raw, out_dir)
        table_judge_calibration(fdf, tdf, out_dir)
        table_human_calibration(fdf, tdf, out_dir)
        table_scores_by_category(fdf, tdf, out_dir)
    except ValueError as e:
        print(f"  [SKIP] No triplet data found ({e}); generating calibration tables without triplet data")
        human_tr_raw = load_human_triplet_raw(annotations_dir)
        table_human_iaa(human_pw_raw, human_tr_raw, out_dir)
        table_judge_calibration(fdf, None, out_dir)
        table_human_calibration(fdf, None, out_dir)
        table_scores_by_category(fdf, None, out_dir)
    except Exception as e:
        import traceback
        print(f"  [ERROR] Triplet figures failed: {e}")
        traceback.print_exc()

    # ── Language analysis figures ─────────────────────────────────────────────
    print("\n── Language analysis figures ─────────────────────────────────────────")
    lang_df, lang_inst_df, corr_turns_df = load_language_data(results_root)
    if lang_df.empty:
        print("  [SKIP] No language_generation_output.json files found.")
    else:
        print(f"  {len(lang_df):,} lang records  |  "
              f"{lang_inst_df['instance_id'].nunique()} instances  |  "
              f"pairs: {lang_df['model_pair'].nunique()}")
        fig_language_radar(lang_df, lang_inst_df, out_dir)             # 32
        fig_language_turn_progression(lang_df, corr_turns_df, out_dir) # 34
        fig_language_top_keywords(lang_df, out_dir)                    # 40

    print(f"\nAll outputs saved to: {out_dir}")


if __name__ == "__main__":
    main()
