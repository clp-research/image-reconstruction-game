#!/usr/bin/env python3
"""
Analyze game outcomes (Success, Lose, Aborted) and round distributions
across experiments and model pairs.

Outputs:
  - Per model-pair and per experiment stacked bar charts for game outcomes
  - Round count distribution histograms
  - Summary tables printed to console
  - All plots saved to results/analysis_plots/
"""

import os
import json
import glob
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
import numpy as np
from collections import defaultdict
from matplotlib.backends.backend_pdf import PdfPages

matplotlib.use('Agg')  # Non-interactive backend

# ── Configuration ──────────────────────────────────────────────────────
RESULTS_DIR = os.path.join(os.path.dirname(__file__), "results")
OUTPUT_DIR = os.path.join(RESULTS_DIR, "analysis_plots")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Skip these directories (test runs, duplicates, etc.)
SKIP_DIRS = {
    "gpt-5.2-t1.0--gpt-image-1.5-t1.0",
    "gpt-5.2-t1.0--gpt-image-1.5-t1.0:test",
    "Qwen3-VL-30B-A3B-Instruct-t0.0--flux.2-klein-4b-t0.0asdasd",
    "human-t0.0--flux.2-klein-4b-t0.0",
    "human-t1.0--flux.2-klein-4b-t1.0",
    "Qwen3-VL-30B-A3B-Instruct-t0.0--flux.2-klein-4b-t0.0",
}

# Color palette
COLORS = {
    'Success': '#2ecc71',
    'Lose': '#e74c3c',
    'Aborted': '#f39c12',
}

MODEL_COLORS = [
    '#3498db', '#e74c3c', '#2ecc71', '#9b59b6',
    '#e67e22', '#1abc9c', '#34495e', '#f1c40f',
]


def short_model_name(name):
    """Shorten model pair names for readability."""
    replacements = {
        'gpt-5.2-t1.0--gpt-image-1.5-t1.0-old': 'GPT5.2+GPTImg1.5 (old)',
        'gpt-5.2-t1.0--gpt-image-1.5-t1.0': 'GPT5.2+GPTImg1.5',
        'Qwen3-VL-30B-A3B-Instruct-t0.0--gpt-image-1.5-t0.0': 'Qwen3-VL-30B+GPTImg1.5',
    }
    return replacements.get(name, name)


def short_experiment_name(name):
    """Shorten experiment names."""
    return name.replace('_0', '').replace('_', ' ')


# ── 1. Load data from raw.csv ─────────────────────────────────────────
def load_outcome_data():
    """Load and pivot raw.csv to get per-instance outcome data."""
    csv_path = os.path.join(RESULTS_DIR, "raw.csv")
    df = pd.read_csv(csv_path)

    # Filter to only the outcome metrics
    outcome_metrics = ['Success', 'Lose', 'Aborted']
    df_outcomes = df[df['metric'].isin(outcome_metrics)].copy()

    # Pivot so each metric is a column
    df_pivot = df_outcomes.pivot_table(
        index=['model', 'experiment', 'episode'],
        columns='metric',
        values='value',
        aggfunc='first'
    ).reset_index()

    return df_pivot


# ── 2. Load round counts from scores.json files ───────────────────────
def load_round_counts():
    """Walk results dirs and count rounds from turn scores in scores.json."""
    records = []

    for model_dir in sorted(os.listdir(RESULTS_DIR)):
        if model_dir in SKIP_DIRS or not os.path.isdir(os.path.join(RESULTS_DIR, model_dir)):
            continue

        game_dir = os.path.join(RESULTS_DIR, model_dir, "multimodal_image_reconstruction")
        if not os.path.isdir(game_dir):
            continue

        for experiment in sorted(os.listdir(game_dir)):
            exp_dir = os.path.join(game_dir, experiment)
            if not os.path.isdir(exp_dir) or experiment.startswith('.'):
                continue

            for instance in sorted(os.listdir(exp_dir)):
                scores_path = os.path.join(exp_dir, instance, "scores.json")
                if not os.path.isfile(scores_path):
                    continue

                try:
                    with open(scores_path) as f:
                        data = json.load(f)

                    turn_scores = data.get("turn scores", {})
                    num_rounds = len(turn_scores)
                    episode_scores = data.get("episode scores", {})
                    success = episode_scores.get("Success", 0)
                    lose = episode_scores.get("Lose", 0)
                    aborted = episode_scores.get("Aborted", 0)

                    # Fix double-counting: an aborted game usually also has "Lose": 1 in scores.json
                    if aborted == 1:
                        lose = 0

                    # Determine describer tokens per round from player_1.requests.json
                    req_file = os.path.join(exp_dir, instance, 'player_1.requests.json')
                    tokens_per_round = []
                    if os.path.exists(req_file):
                        with open(req_file, 'r') as f:
                            req_data = json.load(f)
                            for call_obj in req_data.get('calls', []):
                                usage = call_obj.get('call', {}).get('raw_response_obj', {}).get('usage', {})
                                tokens = usage.get('completion_tokens', 0)
                                if tokens > 0:
                                    tokens_per_round.append(tokens)

                    records.append({
                        'model': model_dir,
                        'experiment': experiment,
                        'instance': instance,
                        'num_rounds': num_rounds,
                        'success': success,
                        'lose': lose,
                        'aborted': aborted,
                        'describer_tokens': tokens_per_round,
                    })
                except (json.JSONDecodeError, KeyError):
                    continue

    return pd.DataFrame(records)


# ── 3. Plotting functions ─────────────────────────────────────────────
def plot_outcomes_per_model(df, pdf=None):
    """Stacked bar chart: game outcomes per model pair (aggregated)."""
    summary = df.groupby('model')[['success', 'lose', 'aborted']].sum()
    summary.index = [short_model_name(m) for m in summary.index]

    fig, ax = plt.subplots(figsize=(12, 6))
    x = np.arange(len(summary))
    width = 0.5

    bars_success = ax.bar(x, summary['success'], width, label='Success',
                          color=COLORS['Success'], edgecolor='white', linewidth=0.5)
    bars_lose = ax.bar(x, summary['lose'], width, bottom=summary['success'],
                       label='Lose', color=COLORS['Lose'], edgecolor='white', linewidth=0.5)
    bars_aborted = ax.bar(x, summary['aborted'], width,
                          bottom=summary['success'] + summary['lose'],
                          label='Aborted', color=COLORS['Aborted'],
                          edgecolor='white', linewidth=0.5)

    # Add count labels
    for i, (s, l, a) in enumerate(zip(summary['success'], summary['lose'], summary['aborted'])):
        total = s + l + a
        if s > 0:
            ax.text(i, s / 2, f'{int(s)}', ha='center', va='center',
                    fontweight='bold', fontsize=10, color='white')
        if l > 0:
            ax.text(i, s + l / 2, f'{int(l)}', ha='center', va='center',
                    fontweight='bold', fontsize=10, color='white')
        if a > 0:
            ax.text(i, s + l + a / 2, f'{int(a)}', ha='center', va='center',
                    fontweight='bold', fontsize=10, color='white')

    ax.set_xlabel('Model Pair', fontsize=12)
    ax.set_ylabel('Number of Games', fontsize=12)
    ax.set_title('Game Outcomes per Model Pair', fontsize=14, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(summary.index, rotation=15, ha='right', fontsize=10)
    ax.legend(fontsize=11, loc='upper right')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    plt.tight_layout()
    fig.savefig(os.path.join(OUTPUT_DIR, "outcomes_per_model.png"), dpi=150)
    if pdf: pdf.savefig(fig)
    plt.close(fig)
    print(f"  ✓ Saved outcomes_per_model.png")


def plot_outcomes_per_experiment(df, pdf=None):
    """Grouped stacked bar chart: outcomes per experiment, grouped by model."""
    models = sorted(df['model'].unique())
    experiments = sorted(df['experiment'].unique())

    fig, ax = plt.subplots(figsize=(20, 8))
    n_models = len(models)
    n_exp = len(experiments)
    width = 0.8 / n_models
    x = np.arange(n_exp)

    for j, model in enumerate(models):
        model_data = df[df['model'] == model]
        for exp_idx, exp in enumerate(experiments):
            exp_data = model_data[model_data['experiment'] == exp]
            s = exp_data['success'].sum()
            l = exp_data['lose'].sum()
            a = exp_data['aborted'].sum()
            offset = x[exp_idx] + j * width - (n_models - 1) * width / 2

            ax.bar(offset, s, width, color=COLORS['Success'],
                   edgecolor='white', linewidth=0.3)
            ax.bar(offset, l, width, bottom=s, color=COLORS['Lose'],
                   edgecolor='white', linewidth=0.3)
            ax.bar(offset, a, width, bottom=s + l, color=COLORS['Aborted'],
                   edgecolor='white', linewidth=0.3)

            total = s + l + a
            if total > 0:
                ax.text(offset, total + 0.2, f'{int(total)}', ha='center',
                        va='bottom', fontsize=7, color='gray')

    # Custom legend
    from matplotlib.patches import Patch
    legend_elements = [
        Patch(facecolor=COLORS['Success'], label='Success'),
        Patch(facecolor=COLORS['Lose'], label='Lose'),
        Patch(facecolor=COLORS['Aborted'], label='Aborted'),
    ]
    # Add model markers
    for j, model in enumerate(models):
        legend_elements.append(
            Patch(facecolor='lightgray', edgecolor='black',
                  label=f'Bar {j + 1}: {short_model_name(model)}')
        )

    ax.set_xlabel('Experiment', fontsize=12)
    ax.set_ylabel('Number of Games', fontsize=12)
    ax.set_title('Game Outcomes per Experiment and Model Pair', fontsize=14,
                 fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels([short_experiment_name(e) for e in experiments],
                       rotation=45, ha='right', fontsize=9)
    ax.legend(handles=legend_elements, fontsize=9, loc='upper right',
              ncol=2)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    plt.tight_layout()
    fig.savefig(os.path.join(OUTPUT_DIR, "outcomes_per_experiment.png"), dpi=150)
    if pdf: pdf.savefig(fig)
    plt.close(fig)
    print(f"  ✓ Saved outcomes_per_experiment.png")


def plot_outcomes_heatmap(df, pdf=None):
    """Heatmap showing success rate per experiment × model."""
    pivot = df.groupby(['model', 'experiment']).apply(
        lambda g: g['success'].sum() / max(len(g), 1)
    ).unstack(fill_value=0)

    pivot.index = [short_model_name(m) for m in pivot.index]
    pivot.columns = [short_experiment_name(c) for c in pivot.columns]

    fig, ax = plt.subplots(figsize=(16, 5))
    im = ax.imshow(pivot.values, cmap='RdYlGn', aspect='auto', vmin=0, vmax=1)

    ax.set_xticks(range(len(pivot.columns)))
    ax.set_xticklabels(pivot.columns, rotation=45, ha='right', fontsize=9)
    ax.set_yticks(range(len(pivot.index)))
    ax.set_yticklabels(pivot.index, fontsize=10)

    for i in range(len(pivot.index)):
        for j in range(len(pivot.columns)):
            val = pivot.values[i, j]
            txt_color = 'white' if val < 0.4 or val > 0.8 else 'black'
            ax.text(j, i, f'{val:.0%}', ha='center', va='center',
                    fontsize=9, color=txt_color, fontweight='bold')

    plt.colorbar(im, ax=ax, label='Success Rate', shrink=0.8)
    ax.set_title('Success Rate per Experiment × Model Pair', fontsize=14,
                 fontweight='bold')
    plt.tight_layout()
    fig.savefig(os.path.join(OUTPUT_DIR, "success_rate_heatmap.png"), dpi=150)
    if pdf: pdf.savefig(fig)
    plt.close(fig)
    print(f"  ✓ Saved success_rate_heatmap.png")


def plot_round_distribution_per_model(df, pdf=None):
    """Histogram of round counts per model pair."""
    models = sorted(df['model'].unique())
    fig, axes = plt.subplots(1, len(models), figsize=(7 * len(models), 5),
                             sharey=True)
    if len(models) == 1:
        axes = [axes]

    for ax, model, color in zip(axes, models, MODEL_COLORS):
        model_data = df[df['model'] == model]['num_rounds']
        bins = range(0, model_data.max() + 2)
        ax.hist(model_data, bins=bins, color=color, edgecolor='white',
                alpha=0.85, align='left')
        ax.set_title(short_model_name(model), fontsize=12, fontweight='bold')
        ax.set_xlabel('Number of Rounds', fontsize=11)
        ax.axvline(model_data.median(), color='black', linestyle='--',
                   linewidth=1.5, label=f'Median: {model_data.median():.0f}')
        ax.axvline(model_data.mean(), color='darkgray', linestyle=':',
                   linewidth=1.5, label=f'Mean: {model_data.mean():.1f}')
        ax.legend(fontsize=9)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)

    axes[0].set_ylabel('Number of Games', fontsize=11)
    fig.suptitle('Distribution of Rounds Played per Model Pair', fontsize=14,
                 fontweight='bold', y=1.02)
    plt.tight_layout()
    fig.savefig(os.path.join(OUTPUT_DIR, "round_distribution_per_model.png"),
                dpi=150, bbox_inches='tight')
    if pdf: pdf.savefig(fig)
    plt.close(fig)
    print(f"  ✓ Saved round_distribution_per_model.png")


def plot_round_distribution_per_experiment(df, pdf=None):
    """Box plot of round counts per experiment, colored by model."""
    models = sorted(df['model'].unique())
    experiments = sorted(df['experiment'].unique())

    fig, ax = plt.subplots(figsize=(20, 7))
    positions = []
    labels = []
    n_models = len(models)

    for i, exp in enumerate(experiments):
        for j, model in enumerate(models):
            pos = i * (n_models + 1) + j
            data = df[(df['model'] == model) & (df['experiment'] == exp)]['num_rounds']
            if len(data) > 0:
                bp = ax.boxplot(data, positions=[pos], widths=0.6,
                                patch_artist=True,
                                boxprops=dict(facecolor=MODEL_COLORS[j % len(MODEL_COLORS)],
                                              alpha=0.7),
                                medianprops=dict(color='black', linewidth=2),
                                flierprops=dict(marker='o', markersize=3))
            positions.append(pos)

        labels.append(short_experiment_name(exp))

    # Set x-ticks at center of each group
    group_centers = [i * (n_models + 1) + (n_models - 1) / 2 for i in range(len(experiments))]
    ax.set_xticks(group_centers)
    ax.set_xticklabels(labels, rotation=45, ha='right', fontsize=9)
    ax.set_ylabel('Number of Rounds', fontsize=11)
    ax.set_title('Round Distribution per Experiment and Model Pair', fontsize=14,
                 fontweight='bold')

    # Legend
    from matplotlib.patches import Patch
    legend_patches = [Patch(facecolor=MODEL_COLORS[j % len(MODEL_COLORS)],
                            label=short_model_name(m), alpha=0.7)
                      for j, m in enumerate(models)]
    ax.legend(handles=legend_patches, fontsize=9, loc='upper right')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    plt.tight_layout()
    fig.savefig(os.path.join(OUTPUT_DIR, "round_distribution_per_experiment.png"),
                dpi=150)
    if pdf: pdf.savefig(fig)
    plt.close(fig)
    print(f"  ✓ Saved round_distribution_per_experiment.png")


def plot_round_vs_outcome(df, pdf=None):
    """Show round distribution split by outcome (Success vs Lose vs Aborted)."""
    models = sorted(df['model'].unique())
    fig, axes = plt.subplots(1, len(models), figsize=(7 * len(models), 5),
                             sharey=True)
    if len(models) == 1:
        axes = [axes]

    for ax, model in zip(axes, models):
        model_data = df[df['model'] == model]

        for outcome, color in [('success', COLORS['Success']),
                                ('lose', COLORS['Lose']),
                                ('aborted', COLORS['Aborted'])]:
            subset = model_data[model_data[outcome] == 1]['num_rounds']
            if len(subset) > 0:
                bins = range(0, df['num_rounds'].max() + 2)
                ax.hist(subset, bins=bins, color=color, alpha=0.6,
                        label=f'{outcome.capitalize()} (n={len(subset)})',
                        edgecolor='white', align='left')

        ax.set_title(short_model_name(model), fontsize=12, fontweight='bold')
        ax.set_xlabel('Number of Rounds', fontsize=11)
        ax.legend(fontsize=9)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)

    axes[0].set_ylabel('Number of Games', fontsize=11)
    fig.suptitle('Rounds Played by Game Outcome', fontsize=14,
                 fontweight='bold', y=1.02)
    plt.tight_layout()
    fig.savefig(os.path.join(OUTPUT_DIR, "rounds_by_outcome.png"),
                dpi=150, bbox_inches='tight')
    if pdf: pdf.savefig(fig)
    plt.close(fig)
    print(f"  ✓ Saved rounds_by_outcome.png")


def plot_token_distribution_per_model(df, pdf=None):
    """Histogram of describer completion tokens per model pair."""
    models = sorted(df['model'].unique())
    fig, axes = plt.subplots(1, len(models), figsize=(7 * len(models), 5), sharey=True)
    if len(models) == 1:
        axes = [axes]

    for ax, model, color in zip(axes, models, MODEL_COLORS):
        model_data = df[df['model'] == model]['describer_tokens']
        # Flatten tokens
        all_tokens = []
        for pk in model_data:
            if isinstance(pk, list):
                all_tokens.extend(pk)
                
        if len(all_tokens) == 0:
            continue
            
        ax.hist(all_tokens, bins=20, color=color, edgecolor='white', alpha=0.85)
        ax.set_title(short_model_name(model), fontsize=12, fontweight='bold')
        ax.set_xlabel('Completion Tokens (Per Round)', fontsize=11)
        
        median_val = np.median(all_tokens)
        mean_val = np.mean(all_tokens)
        ax.axvline(median_val, color='black', linestyle='--', linewidth=1.5, label=f'Median: {median_val:.0f}')
        ax.axvline(mean_val, color='darkgray', linestyle=':', linewidth=1.5, label=f'Mean: {mean_val:.1f}')
        ax.legend(fontsize=9)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)

    axes[0].set_ylabel('Frequency', fontsize=11)
    fig.suptitle('Distribution of Completion Tokens per Model Pair', fontsize=14, fontweight='bold', y=1.02)
    plt.tight_layout()
    fig.savefig(os.path.join(OUTPUT_DIR, "token_distribution_per_model.png"), dpi=150, bbox_inches='tight')
    if pdf: pdf.savefig(fig)
    plt.close(fig)
    print(f"  ✓ Saved token_distribution_per_model.png")


def plot_token_distribution_per_experiment(df, pdf=None):
    """Box plot of describer completion tokens per experiment, colored by model."""
    models = sorted(df['model'].unique())
    experiments = sorted(df['experiment'].unique())

    fig, ax = plt.subplots(figsize=(20, 7))
    positions = []
    labels = []
    n_models = len(models)

    for i, exp in enumerate(experiments):
        for j, model in enumerate(models):
            pos = i * (n_models + 1) + j
            data_series = df[(df['model'] == model) & (df['experiment'] == exp)]['describer_tokens']
            
            # Flatten
            all_tokens = []
            for pk in data_series:
                if isinstance(pk, list):
                    all_tokens.extend(pk)
                    
            if len(all_tokens) > 0:
                ax.boxplot(all_tokens, positions=[pos], widths=0.6,
                           patch_artist=True,
                           boxprops=dict(facecolor=MODEL_COLORS[j % len(MODEL_COLORS)], alpha=0.7),
                           medianprops=dict(color='black', linewidth=2),
                           flierprops=dict(marker='o', markersize=3))
            positions.append(pos)

        labels.append(short_experiment_name(exp))

    group_centers = [i * (n_models + 1) + (n_models - 1) / 2 for i in range(len(experiments))]
    ax.set_xticks(group_centers)
    ax.set_xticklabels(labels, rotation=45, ha='right', fontsize=9)
    ax.set_ylabel('Completion Tokens (Per Round)', fontsize=11)
    ax.set_title('Completion Token Distribution per Experiment and Model Pair', fontsize=14, fontweight='bold')

    from matplotlib.patches import Patch
    legend_patches = [Patch(facecolor=MODEL_COLORS[j % len(MODEL_COLORS)], label=short_model_name(m), alpha=0.7) for j, m in enumerate(models)]
    ax.legend(handles=legend_patches, fontsize=9, loc='upper right')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    plt.tight_layout()
    fig.savefig(os.path.join(OUTPUT_DIR, "token_distribution_per_experiment.png"), dpi=150)
    if pdf: pdf.savefig(fig)
    plt.close(fig)
    print(f"  ✓ Saved token_distribution_per_experiment.png")


def plot_max_tokens_table(df, pdf=None):
    """Plot a cross-table of maximum completion tokens per model and experiment."""
    experiments = sorted(df['experiment'].unique())
    models = sorted(df['model'].unique())

    # Create the table data
    cell_text = []
    for model in models:
        row = []
        for exp in experiments:
            subset = df[(df['model'] == model) & (df['experiment'] == exp)]
            if len(subset) == 0:
                row.append("—")
            else:
                all_tokens = []
                for tk_list in subset['describer_tokens']:
                    if isinstance(tk_list, list):
                        all_tokens.extend(tk_list)
                if all_tokens:
                    row.append(str(np.max(all_tokens)))
                else:
                    row.append("0")
        cell_text.append(row)

    # Make room based on number of columns and rows
    fig, ax = plt.subplots(figsize=(max(16, len(experiments) * 1.5), max(3, len(models) * 1.2)))
    ax.axis('tight')
    ax.axis('off')
    
    col_labels = [short_experiment_name(e) for e in experiments]
    row_labels = [short_model_name(m) for m in models]

    # Add table
    table = ax.table(cellText=cell_text, rowLabels=row_labels, colLabels=col_labels, loc='center', cellLoc='center')
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1.2, 1.8)

    ax.set_title('Maximum Describer Completion Tokens (Per Round) by Experiment', fontsize=14, fontweight='bold', pad=20)
    plt.tight_layout()
    
    fig.savefig(os.path.join(OUTPUT_DIR, "max_tokens_table.png"), dpi=150, bbox_inches='tight')
    if pdf: pdf.savefig(fig)
    plt.close(fig)
    print(f"  ✓ Saved max_tokens_table.png")


def print_summary_tables(df):
    """Print summary statistics to console."""
    print("\n" + "=" * 80)
    print("GAME OUTCOME SUMMARY")
    print("=" * 80)

    # Per model pair
    print("\n── Per Model Pair ──")
    for model in sorted(df['model'].unique()):
        m = df[df['model'] == model]
        total = len(m)
        s = int(m['success'].sum())
        l = int(m['lose'].sum())
        a = int(m['aborted'].sum())

        rounds_data = m['num_rounds']
        r_mean = rounds_data.mean() if not rounds_data.empty else 0
        r_median = rounds_data.median() if not rounds_data.empty else 0
        r_min = rounds_data.min() if not rounds_data.empty else 0
        r_max = rounds_data.max() if not rounds_data.empty else 0

        all_tokens = []
        for tk_list in m['describer_tokens']:
            if isinstance(tk_list, list):
                all_tokens.extend(tk_list)

        t_mean = np.mean(all_tokens) if all_tokens else 0
        t_median = np.median(all_tokens) if all_tokens else 0
        t_min = np.min(all_tokens) if all_tokens else 0
        t_max = np.max(all_tokens) if all_tokens else 0

        print(f"\n  {short_model_name(model)} ({total} games)")
        print(f"    Success: {s:3d} ({s / total * 100:5.1f}%)")
        print(f"    Lose:    {l:3d} ({l / total * 100:5.1f}%)")
        print(f"    Aborted: {a:3d} ({a / total * 100:5.1f}%)")
        print(f"    Rounds — mean: {r_mean:.1f}, "
              f"median: {r_median:.0f}, "
              f"min: {r_min}, max: {r_max}")
        print(f"    Describer Completion Tokens (per round) — mean: {t_mean:.1f}, "
              f"median: {t_median:.0f}, "
              f"min: {t_min}, max: {t_max}")

    # Per experiment
    print("\n\n── Per Experiment ──")
    for exp in sorted(df['experiment'].unique()):
        e = df[df['experiment'] == exp]
        total = len(e)
        s = int(e['success'].sum())
        l = int(e['lose'].sum())
        a = int(e['aborted'].sum())

        rounds_data = e['num_rounds']
        r_mean = rounds_data.mean() if not rounds_data.empty else 0
        r_median = rounds_data.median() if not rounds_data.empty else 0
        r_min = rounds_data.min() if not rounds_data.empty else 0
        r_max = rounds_data.max() if not rounds_data.empty else 0

        all_tokens = []
        for tk_list in e['describer_tokens']:
            if isinstance(tk_list, list):
                all_tokens.extend(tk_list)

        t_mean = np.mean(all_tokens) if all_tokens else 0
        t_median = np.median(all_tokens) if all_tokens else 0
        t_min = np.min(all_tokens) if all_tokens else 0
        t_max = np.max(all_tokens) if all_tokens else 0

        print(f"\n  {short_experiment_name(exp)} ({total} games)")
        print(f"    Success: {s:3d} ({s / total * 100:5.1f}%)")
        print(f"    Lose:    {l:3d} ({l / total * 100:5.1f}%)")
        print(f"    Aborted: {a:3d} ({a / total * 100:5.1f}%)")
        print(f"    Rounds — mean: {r_mean:.1f}, "
              f"median: {r_median:.0f}, "
              f"min: {r_min}, max: {r_max}")
        print(f"    Describer Completion Tokens (per round) — mean: {t_mean:.1f}, "
              f"median: {t_median:.0f}, "
              f"min: {t_min}, max: {t_max}")

    # Cross-table
    print("\n\n── Detailed Cross-Table (Success / Lose / Aborted) ──")
    experiments = sorted(df['experiment'].unique())
    models = sorted(df['model'].unique())

    # Header
    exp_short = [short_experiment_name(e) for e in experiments]
    header = f"{'Model':<30s}"
    for e in exp_short:
        header += f" | {e:>20s}"
    print(header)
    print("-" * len(header))

    for model in models:
        row = f"{short_model_name(model):<30s}"
        for exp in experiments:
            subset = df[(df['model'] == model) & (df['experiment'] == exp)]
            if len(subset) == 0:
                row += f" | {'—':>20s}"
            else:
                s = int(subset['success'].sum())
                l = int(subset['lose'].sum())
                a = int(subset['aborted'].sum())
                row += f" | {f'{s}S/{l}L/{a}A':>20s}"
        print(row)

    # Cross-table for Max Describer Tokens
    print("\n\n── Detailed Cross-Table (Max Describer Completion Tokens) ──")
    print(header)
    print("-" * len(header))

    for model in models:
        row = f"{short_model_name(model):<30s}"
        for exp in experiments:
            subset = df[(df['model'] == model) & (df['experiment'] == exp)]
            if len(subset) == 0:
                row += f" | {'—':>20s}"
            else:
                all_tokens = []
                for tk_list in subset['describer_tokens']:
                    if isinstance(tk_list, list):
                        all_tokens.extend(tk_list)
                max_tok = str(int(np.max(all_tokens))) if all_tokens else "0"
                row += f" | {max_tok:>20s}"
        print(row)

    print()


# ── Main ──────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("Loading round counts from scores.json files...")
    df = load_round_counts()
    print(f"  Found {len(df)} game instances across {df['model'].nunique()} model pairs "
          f"and {df['experiment'].nunique()} experiments.")

    print("\nGenerating plots and pretty PDF report...")
    pdf_path = os.path.join(OUTPUT_DIR, "game_outcomes_report.pdf")
    with PdfPages(pdf_path) as pdf:
        plot_outcomes_per_model(df, pdf)
        plot_outcomes_per_experiment(df, pdf)
        plot_outcomes_heatmap(df, pdf)
        plot_round_distribution_per_model(df, pdf)
        plot_round_distribution_per_experiment(df, pdf)
        plot_round_vs_outcome(df, pdf)
        plot_token_distribution_per_model(df, pdf)
        plot_token_distribution_per_experiment(df, pdf)
        plot_max_tokens_table(df, pdf)
    print(f"  ✓ Saved combined report PDF to {pdf_path}")

    print_summary_tables(df)
    
    print(f"\n✅ All individual plots and report saved to: {OUTPUT_DIR}")
