"""
analyze_token_budget.py

Compares image-reconstruction game performance across three describer token
budgets: 10, 50, and 200 tokens per turn (gpt-5.2 / gpt-image-1.5 pair).

Produces three figures saved to <out_dir>/tables-figures/:

  fig_T1_final_scores.pdf        — Mean final-turn score per judge × budget
  fig_T3_convergence_outcome.pdf — Stacked outcome bar (improved/stable/regressed/no-refinement)
  fig_T5_triplet_preference.pdf  — % final-turn image preferred per judge × budget

Usage:
  python analyze_token_budget.py
  python analyze_token_budget.py --out-dir /path/to/output
"""

import argparse
import json
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd

# ── paths ─────────────────────────────────────────────────────────────────────

_SCRIPT_DIR  = Path(__file__).parent
_PROJECT_DIR = _SCRIPT_DIR.parent   # PM-CLEM-2025/

ROOTS = {
    10:  _PROJECT_DIR / "limited_tokens_new_results" / "updated" / "results_10",
    50:  _PROJECT_DIR / "limited_tokens_new_results" / "updated" / "results_50",
    200: _PROJECT_DIR / "multimodal_image_reconstruction" / "results",
}
MODEL_FILTER_200 = "gpt-5.2-t1.0--gpt-image-1.5"  # exact pair; "gpt-5.2" alone also matches gpt-5.2--gemini-3.1-nanobanana

# ── visual style ──────────────────────────────────────────────────────────────

BUDGET_COLORS = {10: "#D62728", 50: "#FF7F0E", 200: "#2CA02C"}
BUDGET_LABELS = {10: "10 tok", 50: "50 tok", 200: "200 tok"}
BUDGETS = [10, 50, 200]

JUDGE_COLORS = {"GPT": "#4C72B0", "Claude": "#DD8452", "Qwen3": "#8172B2"}
PW_JUDGES    = ["GPT", "Claude", "Qwen3"]
TR_JUDGES    = ["GPT", "Claude", "Qwen", "LipSim"]

OUTCOME_COLORS = {
    "Improved":       "#2CA02C",
    "Stable":         "#AEC7E8",
    "Regressed":      "#D62728",
    "No Refinement":  "#C7C7C7",
}
OUTCOME_ORDER = ["Improved", "Stable", "Regressed", "No Refinement"]

CAT_ORDER  = ["Bar_Graph", "Functions", "Geometry", "Line_Graph",
              "Pie_Graph", "Simple_Shapes", "Visual_Genome"]
DIFF_ORDER = ["easy", "hard"]

JUDGE_FILES    = {"GPT":   "gpt_image_similarity.json",
                  "Claude": "claude_image_similarity.json",
                  "Qwen3":  "qwen_image_similarity.json"}
TRIPLET_FILES  = {"GPT":   "gpt_triplet_preference.json",
                  "Claude": "claude_triplet_preference.json",
                  "Qwen":   "qwen_triplet_preference.json"}
LIPSIM_FILE    = "lipsim_triplet_similarity.json"

# ── data loading ──────────────────────────────────────────────────────────────

_SKIP = {"tables-figures", "venv", "__pycache__", ".git", ".DS_Store"}


def parse_experiment(name: str) -> tuple[str, str]:
    m = re.match(r"^(.+?)_(easy|hard)_.*$", name)
    return (m.group(1), m.group(2)) if m else (name, "unknown")


def load_pairwise(root: Path, model_filter: str | None = None) -> pd.DataFrame:
    records = []
    for model_dir in sorted(root.iterdir()):
        if not model_dir.is_dir() or model_dir.name in _SKIP:
            continue
        if model_filter and model_filter not in model_dir.name:
            continue
        mmi = model_dir / "multimodal_image_reconstruction"
        if not mmi.is_dir():
            continue
        for exp_dir in sorted(mmi.iterdir()):
            if not exp_dir.is_dir():
                continue
            cat, diff = parse_experiment(exp_dir.name)
            for inst_dir in sorted(exp_dir.iterdir()):
                if not inst_dir.is_dir() or not inst_dir.name.startswith("instance_"):
                    continue
                inst_id = int(inst_dir.name.split("_")[1])
                for judge, fname in JUDGE_FILES.items():
                    fpath = inst_dir / fname
                    if not fpath.exists():
                        continue
                    scores = json.load(open(fpath))
                    for img_name, score in scores.items():
                        if score is None:
                            continue
                        try:
                            turn = int(Path(img_name).stem)
                        except ValueError:
                            continue
                        records.append({
                            "experiment": exp_dir.name,
                            "category":   cat,
                            "difficulty": diff,
                            "instance_id": inst_id,
                            "judge":  judge,
                            "turn":   turn,
                            "score":  float(score),
                        })
    return pd.DataFrame(records)


def load_triplet(root: Path, model_filter: str | None = None) -> pd.DataFrame:
    records = []
    for model_dir in sorted(root.iterdir()):
        if not model_dir.is_dir() or model_dir.name in _SKIP:
            continue
        if model_filter and model_filter not in model_dir.name:
            continue
        mmi = model_dir / "multimodal_image_reconstruction"
        if not mmi.is_dir():
            continue
        for exp_dir in sorted(mmi.iterdir()):
            if not exp_dir.is_dir():
                continue
            cat, diff = parse_experiment(exp_dir.name)
            for inst_dir in sorted(exp_dir.iterdir()):
                if not inst_dir.is_dir() or not inst_dir.name.startswith("instance_"):
                    continue
                inst_id = int(inst_dir.name.split("_")[1])
                # LipSim
                lpath = inst_dir / LIPSIM_FILE
                if lpath.exists():
                    d = json.load(open(lpath))
                    pref = d.get("preferred_file", "")
                    final = d.get("final_file", "")
                    records.append({
                        "category": cat, "difficulty": diff, "instance_id": inst_id,
                        "judge": "LipSim",
                        "final_preferred": int(pref == final),
                        "turn0_dist": d.get("turn0_distance"),
                        "final_dist": d.get("final_distance"),
                    })
                for judge, fname in TRIPLET_FILES.items():
                    fpath = inst_dir / fname
                    if not fpath.exists():
                        continue
                    d = json.load(open(fpath))
                    pref  = d.get("preferred_file", "")
                    final = d.get("final_file", "")
                    records.append({
                        "category": cat, "difficulty": diff, "instance_id": inst_id,
                        "judge": judge,
                        "final_preferred": int(pref == final),
                        "turn0_dist": None, "final_dist": None,
                    })
    return pd.DataFrame(records)



def final_turn_df(df: pd.DataFrame) -> pd.DataFrame:
    idx = df.groupby(["experiment", "instance_id", "judge"])["turn"].transform("max")
    return df[df["turn"] == idx].copy()


# ── helpers ───────────────────────────────────────────────────────────────────

def save_fig(fig: plt.Figure, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"  ✓  {path.name}")


def apply_style() -> None:
    plt.rcParams.update({
        "font.family":       "sans-serif",
        "axes.spines.top":   False,
        "axes.spines.right": False,
        "axes.grid":         True,
        "grid.alpha":        0.3,
        "figure.dpi":        150,
    })


# ── figures ───────────────────────────────────────────────────────────────────

def fig_final_scores(fdfs: dict[int, pd.DataFrame], out_dir: Path) -> None:
    """fig_T1 — Mean final-turn similarity score per judge × token budget."""
    fig, ax = plt.subplots(figsize=(8, 5))

    n_judges = len(PW_JUDGES)
    x = np.arange(n_judges)
    width = 0.22
    offsets = np.linspace(-(len(BUDGETS) - 1) / 2 * width,
                           (len(BUDGETS) - 1) / 2 * width,
                           len(BUDGETS))

    for off, budget in zip(offsets, BUDGETS):
        fdf = fdfs[budget]
        means, sems = [], []
        for judge in PW_JUDGES:
            sub = fdf[fdf["judge"] == judge]["score"]
            means.append(sub.mean())
            sems.append(sub.sem())
        bars = ax.bar(x + off, means, width * 0.92,
                      yerr=sems, capsize=3,
                      color=BUDGET_COLORS[budget],
                      label=BUDGET_LABELS[budget], alpha=0.88)
        for bar, m in zip(bars, means):
            ax.text(bar.get_x() + bar.get_width() / 2,
                    bar.get_height() + 0.08,
                    f"{m:.2f}", ha="center", va="bottom", fontsize=9)

    ax.set_xticks(x)
    ax.set_xticklabels(PW_JUDGES, fontsize=12)
    ax.set_ylabel("Mean Final-Turn Similarity Score (1–10)", fontsize=12)
    ax.set_ylim(0, 10.5)
    ax.set_title("Effect of Token Budget on Final-Turn Score",
                 fontsize=13, fontweight="bold")
    ax.legend(title="Token budget", fontsize=10, title_fontsize=10)
    ax.tick_params(labelsize=11)
    fig.tight_layout()
    save_fig(fig, out_dir / "fig_T1_final_scores.pdf")



def fig_convergence_outcome(dfs: dict[int, pd.DataFrame], out_dir: Path) -> None:
    """fig_T3 — Stacked outcome bar (Improved/Stable/Regressed/No Refinement)
    per token budget, pooled across judges."""
    # build per-(budget, judge, instance) outcome
    rows = []
    for budget, df in dfs.items():
        for (judge, exp, inst), grp in df.groupby(["judge", "experiment", "instance_id"]):
            grp = grp.sort_values("turn")
            turns  = list(grp["turn"])
            scores = list(grp["score"])
            if len(scores) < 2:
                outcome = "No Refinement"
            else:
                delta = scores[-1] - scores[0]
                outcome = ("Improved" if delta > 0
                           else "Stable" if delta == 0
                           else "Regressed")
            rows.append({"budget": budget, "judge": judge,
                         "instance_id": inst, "outcome": outcome})
    odf = pd.DataFrame(rows)

    counts = (odf.groupby(["budget", "outcome"])["instance_id"]
                 .count().unstack(fill_value=0))
    for col in OUTCOME_ORDER:
        if col not in counts.columns:
            counts[col] = 0
    counts = counts[OUTCOME_ORDER]
    pct = counts.div(counts.sum(axis=1), axis=0) * 100

    fig, ax = plt.subplots(figsize=(7, 4.5))
    x = np.arange(len(BUDGETS))
    bottoms = np.zeros(len(BUDGETS))
    for outcome in OUTCOME_ORDER:
        vals = [pct.loc[b, outcome] if b in pct.index else 0 for b in BUDGETS]
        bars = ax.bar(x, vals, 0.55, bottom=bottoms,
                      color=OUTCOME_COLORS[outcome], label=outcome, alpha=0.88)
        for bar, v, bot in zip(bars, vals, bottoms):
            if v >= 5:
                ax.text(bar.get_x() + bar.get_width() / 2,
                        bot + v / 2, f"{v:.0f}%",
                        ha="center", va="center",
                        fontsize=10, color="white", fontweight="bold")
        bottoms += np.array(vals)

    ax.set_xticks(x)
    ax.set_xticklabels([BUDGET_LABELS[b] for b in BUDGETS], fontsize=12)
    ax.set_ylabel("Episodes (%)", fontsize=12)
    ax.set_ylim(0, 108)
    ax.set_title(
        "Convergence Outcome ($\\Delta$ = final $-$ baseline)  —  All judges (pooled)",
        fontsize=11, fontweight="bold")
    ax.legend(fontsize=10, loc="upper right")
    ax.tick_params(labelsize=11)
    fig.tight_layout()
    save_fig(fig, out_dir / "fig_T3_convergence_outcome.pdf")



def fig_triplet_preference(tdfs: dict[int, pd.DataFrame], out_dir: Path) -> None:
    """fig_T5 — % final-turn image preferred per judge × token budget."""
    fig, ax = plt.subplots(figsize=(9, 5))

    x = np.arange(len(TR_JUDGES))
    width = 0.22
    offsets = np.linspace(-(len(BUDGETS) - 1) / 2 * width,
                           (len(BUDGETS) - 1) / 2 * width,
                           len(BUDGETS))

    for off, budget in zip(offsets, BUDGETS):
        tdf = tdfs[budget]
        means, sems = [], []
        for judge in TR_JUDGES:
            sub = tdf[tdf["judge"] == judge]["final_preferred"]
            if sub.empty:
                means.append(np.nan); sems.append(0)
                continue
            means.append(sub.mean() * 100)
            sems.append(sub.sem() * 100)
        bars = ax.bar(x + off, means, width * 0.92,
                      yerr=sems, capsize=3,
                      color=BUDGET_COLORS[budget],
                      label=BUDGET_LABELS[budget], alpha=0.88)
        for bar, m in zip(bars, means):
            if not np.isnan(m):
                ax.text(bar.get_x() + bar.get_width() / 2,
                        bar.get_height() + 0.8,
                        f"{m:.0f}%", ha="center", va="bottom", fontsize=8.5)

    ax.axhline(50, color="red", ls="--", lw=1.2, alpha=0.6, label="Chance (50%)")
    ax.set_xticks(x)
    ax.set_xticklabels(TR_JUDGES, fontsize=12)
    ax.set_ylabel("% Final-Turn Image Preferred over Turn-0", fontsize=12)
    ax.set_ylim(0, 108)
    ax.set_title("Triplet Preference Rate by Token Budget",
                 fontsize=13, fontweight="bold")
    ax.legend(title="Token budget", fontsize=10, title_fontsize=10)
    ax.tick_params(labelsize=11)
    fig.tight_layout()
    save_fig(fig, out_dir / "fig_T5_triplet_preference.pdf")



# ── main ──────────────────────────────────────────────────────────────────────

def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default=None,
                   help="Output directory (default: <script_dir>/tables-figures)")
    return p.parse_args()


def main():
    args    = parse_args()
    out_dir = Path(args.out_dir) if args.out_dir else _PROJECT_DIR / "tables-figures"
    out_dir.mkdir(parents=True, exist_ok=True)

    apply_style()

    print("Loading pairwise score data …")
    dfs  = {}
    fdfs = {}
    for budget in BUDGETS:
        mf = MODEL_FILTER_200 if budget == 200 else None
        df = load_pairwise(ROOTS[budget], mf)
        dfs[budget]  = df
        fdfs[budget] = final_turn_df(df)
        n = fdfs[budget][fdfs[budget]["judge"] == "GPT"].shape[0]
        print(f"  Budget {budget}: {n} final-turn instances (GPT)")

    print("\nLoading triplet / LipSim data …")
    tdfs = {}
    for budget in BUDGETS:
        mf = MODEL_FILTER_200 if budget == 200 else None
        tdfs[budget] = load_triplet(ROOTS[budget], mf)
        n = tdfs[budget][tdfs[budget]["judge"] == "LipSim"].shape[0]
        print(f"  Budget {budget}: {n} LipSim instances")

    print(f"\nSaving figures → {out_dir}\n")
    fig_final_scores(fdfs, out_dir)
    fig_convergence_outcome(dfs, out_dir)
    fig_triplet_preference(tdfs, out_dir)

    print("\nDone.")


if __name__ == "__main__":
    main()
