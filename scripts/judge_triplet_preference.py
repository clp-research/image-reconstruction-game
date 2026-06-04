"""
judge_triplet_preference.py

Builds a triplet for each instance:
  (target, turn_0_image, final_turn_image)

The two generated images are shuffled so the judge doesn't know which is
which, and it is asked a single binary question:
  "Which generated image is more similar to the target? Answer 1 or 2."

Folder layout expected (same as judge_image_similarity.py):
  <results_root>/
    <model_folder>/
      multimodal_image_reconstruction/
        <experiment>/
          <instance_00000>/
            original.jpeg
            generated_images/
              0.png
              1.png
              ...
              N.png   ← final turn

Output (written into each instance folder):
  gpt_triplet_preference.json    (--model gpt or --model both/all)
  claude_triplet_preference.json (--model claude or --model both/all)
  qwen_triplet_preference.json   (--model qwen or --model all)

Each JSON has the form:
{
  "turn0_file": "0.png",
  "final_file": "5.png",
  "image_1_file": "5.png",    <- shown as "Image 1" (shuffled)
  "image_2_file": "0.png",    <- shown as "Image 2" (shuffled)
  "preferred": 2,              <- model's answer: 1 or 2
  "preferred_file": "0.png",  <- which file was preferred
  "turn0_preferred": true      <- true if turn_0 image was preferred
}

Usage examples:
  python judge_triplet_preference.py --model gpt
  python judge_triplet_preference.py --model claude
  python judge_triplet_preference.py --model qwen
  python judge_triplet_preference.py --model both
  python judge_triplet_preference.py --model all
  python judge_triplet_preference.py --model gpt --results-root /path/to/results
  python judge_triplet_preference.py --model gpt --skip-existing
  python judge_triplet_preference.py --model gpt --dry-run
"""

import argparse
import base64
import json
import os
import random
import re
import time
from pathlib import Path

from dotenv import load_dotenv

# ---------------------------------------------------------------------------
# Prompt
# ---------------------------------------------------------------------------
PREFERENCE_PROMPT = """Image A is the target image. Image 1 and Image 2 are two generated images.

Which generated image is more similar to the target image (Image A)?

Respond with ONLY a single digit: 1 or 2."""


# ---------------------------------------------------------------------------
# Image helpers  (identical to judge_image_similarity.py)
# ---------------------------------------------------------------------------
def load_image_b64(path: Path) -> tuple[str, str]:
    """Return (base64_data, media_type) for a JPEG or PNG image."""
    with open(path, "rb") as f:
        raw = f.read()
    if raw[:3] == b"\xff\xd8\xff":
        media_type = "image/jpeg"
    elif raw[:4] == b"\x89PNG":
        media_type = "image/png"
    else:
        suffix = path.suffix.lower()
        media_type = "image/jpeg" if suffix in (".jpg", ".jpeg") else "image/png"
    data = base64.b64encode(raw).decode("utf-8")
    return data, media_type


def extract_preference(text: str) -> int | None:
    """Extract 1 or 2 from the model's response."""
    text = text.strip()
    if text in ("1", "2"):
        return int(text)
    matches = re.findall(r"\b([12])\b", text)
    if matches:
        return int(matches[0])
    return None


# ---------------------------------------------------------------------------
# API call helpers
# ---------------------------------------------------------------------------
def call_openai_triplet(
    client, model_name: str, target: Path, img1: Path, img2: Path
) -> tuple[int | None, bool]:
    """Call OpenAI-compatible vision API for triplet preference.
    Returns (preferred: 1|2, was_retryable_error)."""
    tgt_b64, tgt_mime = load_image_b64(target)
    i1_b64, i1_mime = load_image_b64(img1)
    i2_b64, i2_mime = load_image_b64(img2)

    max_attempts = 2
    retryable_error = False
    for attempt in range(1, max_attempts + 1):
        try:
            response = client.chat.completions.create(
                model=model_name,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": PREFERENCE_PROMPT},
                            {
                                "type": "image_url",
                                "image_url": {"url": f"data:{tgt_mime};base64,{tgt_b64}"},
                            },
                            {
                                "type": "image_url",
                                "image_url": {"url": f"data:{i1_mime};base64,{i1_b64}"},
                            },
                            {
                                "type": "image_url",
                                "image_url": {"url": f"data:{i2_mime};base64,{i2_b64}"},
                            },
                        ],
                    }
                ],
                max_completion_tokens=16,
                temperature=0.0,
            )
            raw = response.choices[0].message.content.strip()
            pref = extract_preference(raw)
            if pref is None:
                print(f"  [WARN] Could not parse preference from GPT response: {repr(raw)}")
            return pref, False
        except Exception as e:
            msg = str(e).lower()
            if "rate limit" in msg or "too many requests" in msg or "429" in msg:
                print("  OpenAI rate limit hit. Sleeping 60 s...")
                time.sleep(60)
                retryable_error = True
                if attempt < max_attempts:
                    continue
            elif any(k in msg for k in ["timeout", "temporarily", "unavailable", "503", "bad gateway", "502"]):
                print("  OpenAI temporary error. Sleeping 30 s...")
                time.sleep(30)
                retryable_error = True
                if attempt < max_attempts:
                    continue
            print(f"  Error calling OpenAI API: {e}")
            return None, retryable_error
    return None, retryable_error


def _extract_claude_text(response) -> str:
    """Best-effort text extraction from Anthropic content blocks."""
    content = getattr(response, "content", None)
    if isinstance(content, str):
        return content.strip()
    if isinstance(content, list) and content:
        first = content[0]
        text = getattr(first, "text", None)
        if text is None and isinstance(first, dict):
            text = first.get("text") or first.get("content")
        if text is None:
            text = str(first)
        return text.strip()
    return ""


def call_anthropic_triplet(
    client, model_name: str, target: Path, img1: Path, img2: Path
) -> tuple[int | None, bool]:
    """Call Anthropic (Foundry) vision API for triplet preference."""
    tgt_b64, tgt_mime = load_image_b64(target)
    i1_b64, i1_mime = load_image_b64(img1)
    i2_b64, i2_mime = load_image_b64(img2)

    max_attempts = 2
    retryable_error = False
    for attempt in range(1, max_attempts + 1):
        try:
            response = client.messages.create(
                model=model_name,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": PREFERENCE_PROMPT},
                            {
                                "type": "image",
                                "source": {
                                    "type": "base64",
                                    "media_type": tgt_mime,
                                    "data": tgt_b64,
                                },
                            },
                            {
                                "type": "image",
                                "source": {
                                    "type": "base64",
                                    "media_type": i1_mime,
                                    "data": i1_b64,
                                },
                            },
                            {
                                "type": "image",
                                "source": {
                                    "type": "base64",
                                    "media_type": i2_mime,
                                    "data": i2_b64,
                                },
                            },
                        ],
                    }
                ],
                max_tokens=16,
                temperature=0.0,
            )
            raw = _extract_claude_text(response)
            pref = extract_preference(raw)
            if pref is None:
                print(f"  [WARN] Could not parse preference from Claude response: {repr(raw)}")
            return pref, False
        except Exception as e:
            msg = str(e).lower()
            if "rate limit" in msg or "too many requests" in msg or "429" in msg:
                print("  Anthropic rate limit hit. Sleeping 60 s...")
                time.sleep(60)
                retryable_error = True
                if attempt < max_attempts:
                    continue
            elif any(k in msg for k in ["timeout", "temporarily", "unavailable", "503", "bad gateway", "502"]):
                print("  Anthropic temporary error. Sleeping 30 s...")
                time.sleep(30)
                retryable_error = True
                if attempt < max_attempts:
                    continue
            print(f"  Error calling Anthropic API: {e}")
            return None, retryable_error
    return None, retryable_error


def call_qwen_triplet(
    client, model_name: str, target: Path, img1: Path, img2: Path
) -> tuple[int | None, bool]:
    """Call Qwen3-VL via OpenAI-compatible API for triplet preference."""
    tgt_b64, tgt_mime = load_image_b64(target)
    i1_b64, i1_mime = load_image_b64(img1)
    i2_b64, i2_mime = load_image_b64(img2)

    max_attempts = 2
    retryable_error = False
    for attempt in range(1, max_attempts + 1):
        try:
            response = client.chat.completions.create(
                model=model_name,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": PREFERENCE_PROMPT},
                            {
                                "type": "image_url",
                                "image_url": {"url": f"data:{tgt_mime};base64,{tgt_b64}"},
                            },
                            {
                                "type": "image_url",
                                "image_url": {"url": f"data:{i1_mime};base64,{i1_b64}"},
                            },
                            {
                                "type": "image_url",
                                "image_url": {"url": f"data:{i2_mime};base64,{i2_b64}"},
                            },
                        ],
                    }
                ],
                max_completion_tokens=64,
                temperature=0.0,
                extra_body={"chat_template_kwargs": {"enable_thinking": False}},
            )
            raw = response.choices[0].message.content.strip()
            pref = extract_preference(raw)
            if pref is None:
                print(f"  [WARN] Could not parse preference from Qwen response: {repr(raw)}")
            return pref, False
        except Exception as e:
            msg = str(e).lower()
            if "rate limit" in msg or "too many requests" in msg or "429" in msg:
                print("  Qwen rate limit hit. Sleeping 60 s...")
                time.sleep(60)
                retryable_error = True
                if attempt < max_attempts:
                    continue
            elif any(k in msg for k in ["timeout", "temporarily", "unavailable", "503", "bad gateway", "502"]):
                print("  Qwen temporary error. Sleeping 30 s...")
                time.sleep(30)
                retryable_error = True
                if attempt < max_attempts:
                    continue
            print(f"  Error calling Qwen API: {e}")
            return None, retryable_error
    return None, retryable_error


# ---------------------------------------------------------------------------
# Directory traversal
# ---------------------------------------------------------------------------
def find_instance_dirs(results_root: Path) -> list[Path]:
    """Walk the results tree and return every path that contains
    both 'original.jpeg' and a 'generated_images' subdirectory."""
    instances = []
    for dirpath, dirnames, filenames in os.walk(results_root):
        p = Path(dirpath)
        has_original = "original.jpeg" in filenames or "original.jpg" in filenames
        if has_original and (p / "generated_images").is_dir():
            instances.append(p)
    instances.sort()
    return instances


def get_turn0_and_final(instance_dir: Path) -> tuple[Path, Path] | None:
    """Return (turn_0_path, final_turn_path) from generated_images/.
    Supports .png, .jpg, and .jpeg generated images so that experiments
    that use JPEG output (e.g. gpt-5.2 -- gemini) are included.
    Returns None if fewer than 2 images exist or turn_0 is missing."""
    gen_dir = instance_dir / "generated_images"
    # Collect all numerically-named images regardless of extension
    images = [
        p for p in gen_dir.iterdir()
        if p.suffix.lower() in (".png", ".jpg", ".jpeg") and p.stem.isdigit()
    ]
    images.sort(key=lambda p: int(p.stem))
    if len(images) < 2:
        return None
    # turn0 is whichever file has stem "0", regardless of extension
    turn0_candidates = [p for p in images if p.stem == "0"]
    if not turn0_candidates:
        return None
    turn0 = turn0_candidates[0]
    final = images[-1]
    if final == turn0:
        return None  # only one image
    return turn0, final


# ---------------------------------------------------------------------------
# Per-instance processing
# ---------------------------------------------------------------------------
def process_instance(
    instance_dir: Path,
    call_fn,            # callable(target, img1, img2) -> (preferred: 1|2, retryable)
    output_filename: str,
    skip_existing: bool,
    dry_run: bool,
) -> dict:
    """Judge the triplet for one instance. Returns stats dict."""
    output_path = instance_dir / output_filename

    if skip_existing and output_path.exists():
        try:
            existing = json.loads(output_path.read_text())
            if existing.get("preferred_file") is not None:
                print(f"  [CACHED] already judged → preferred={existing['preferred_file']}")
                return {"skipped": 1, "processed": 0, "failures": 0}
        except (json.JSONDecodeError, KeyError):
            pass

    original = (
        (instance_dir / "original.jpeg")
        if (instance_dir / "original.jpeg").exists()
        else (instance_dir / "original.jpg")
    )

    pair = get_turn0_and_final(instance_dir)
    if pair is None:
        print(f"  [SKIP] Need at least 2 generated images (0.png + final); skipping {instance_dir}")
        return {"skipped": 1, "processed": 0, "failures": 0}

    turn0_path, final_path = pair

    if dry_run:
        print(
            f"  [DRY-RUN] Would judge triplet: target vs "
            f"(turn0={turn0_path.name}, final={final_path.name})"
        )
        return {"skipped": 0, "processed": 0, "failures": 0}

    # Shuffle: decide which image is "Image 1" and which is "Image 2"
    candidates = [turn0_path, final_path]
    random.shuffle(candidates)
    img1_path, img2_path = candidates

    print(
        f"  Judging triplet: target | Image1={img1_path.name} | Image2={img2_path.name}"
    )

    preferred, retryable = call_fn(original, img1_path, img2_path)

    if preferred is None:
        print(f"  [FAIL] Could not get preference")
        return {"skipped": 0, "processed": 0, "failures": 1}

    preferred_file = img1_path.name if preferred == 1 else img2_path.name

    result = {
        "turn0_file": turn0_path.name,
        "final_file": final_path.name,
        "preferred_file": preferred_file,
    }

    output_path.write_text(json.dumps(result, indent=2))
    print(f"  → preferred={preferred_file} | saved → {output_path}")
    return {"skipped": 0, "processed": 1, "failures": 0}


# ---------------------------------------------------------------------------
# Client factories  (identical to judge_image_similarity.py)
# ---------------------------------------------------------------------------
def build_openai_client():
    from openai import OpenAI
    base_url = os.getenv("BASE_URL")
    api_key = os.getenv("OPENAI_API_KEY")
    if not base_url or not api_key:
        raise ValueError("Missing BASE_URL or OPENAI_API_KEY environment variables")
    return OpenAI(base_url=base_url, api_key=api_key)


def build_anthropic_client():
    from anthropic import AnthropicFoundry
    base_url = os.getenv("ANTHROPIC_BASE_URL")
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not base_url or not api_key:
        raise ValueError("Missing ANTHROPIC_BASE_URL or ANTHROPIC_API_KEY environment variables")
    return AnthropicFoundry(api_key=api_key, base_url=base_url)


def build_qwen_client():
    import httpx
    from openai import OpenAI
    base_url = os.getenv("QWEN_BASE_URL")
    api_key = os.getenv("QWEN_API_KEY", "EMPTY")
    if not base_url:
        raise ValueError("Missing QWEN_BASE_URL environment variable")
    return OpenAI(
        base_url=base_url,
        api_key=api_key,
        http_client=httpx.Client(verify=False),
    )


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def parse_args():
    p = argparse.ArgumentParser(
        description=(
            "Triplet preference annotation: ask GPT / Claude / Qwen which of "
            "two generated images (turn_0 vs final_turn) is more similar to the target."
        ),
    )
    p.add_argument(
        "--model",
        required=True,
        choices=["gpt", "claude", "qwen", "both", "all"],
        help="'both' = GPT + Claude; 'all' = GPT + Claude + Qwen3.",
    )
    p.add_argument(
        "--results-root",
        default=None,
        help="Path to the results folder. Defaults to the directory of this script.",
    )
    p.add_argument(
        "--gpt-model",
        default="gpt-5.2",
        help="OpenAI model name (default: gpt-5.2)",
    )
    p.add_argument(
        "--claude-model",
        default="claude-sonnet-4-5",
        help="Anthropic model name (default: claude-sonnet-4-5)",
    )
    p.add_argument(
        "--qwen-model",
        default="Qwen/Qwen3-VL-30B-A3B-Instruct-FP8",
        help="Qwen model name (default: Qwen/Qwen3-VL-30B-A3B-Instruct-FP8)",
    )
    p.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Random seed for shuffle reproducibility (default: None = random each run).",
    )
    p.add_argument(
        "--skip-existing",
        action="store_true",
        help="Skip instances whose output JSON already has a non-null preference.",
    )
    p.add_argument(
        "--dry-run",
        action="store_true",
        help="Print what would be done without calling any API.",
    )
    p.add_argument(
        "--max-failures",
        type=int,
        default=20,
        help="Stop after this many cumulative API failures (default: 20).",
    )
    return p.parse_args()


def main():
    load_dotenv()
    args = parse_args()

    if args.seed is not None:
        random.seed(args.seed)

    # Resolve results root
    results_root = Path(args.results_root) if args.results_root else Path(__file__).parent / "results"
    print(f"Results root: {results_root}")

    instances = find_instance_dirs(results_root)
    print(f"Found {len(instances)} instance folders.\n")

    if not instances:
        print("No instance folders found. Exiting.")
        return

    # Build judging tasks
    tasks: list[tuple] = []  # (call_fn, output_filename, label)

    if args.model in ("gpt", "both", "all"):
        if not args.dry_run:
            gpt_client = build_openai_client()
            gpt_model = args.gpt_model
            tasks.append((
                lambda tgt, i1, i2, c=gpt_client, m=gpt_model: call_openai_triplet(c, m, tgt, i1, i2),
                "gpt_triplet_preference.json",
                "GPT",
            ))
        else:
            tasks.append((None, "gpt_triplet_preference.json", "GPT"))

    if args.model in ("claude", "both", "all"):
        if not args.dry_run:
            claude_client = build_anthropic_client()
            claude_model = args.claude_model
            tasks.append((
                lambda tgt, i1, i2, c=claude_client, m=claude_model: call_anthropic_triplet(c, m, tgt, i1, i2),
                "claude_triplet_preference.json",
                "Claude",
            ))
        else:
            tasks.append((None, "claude_triplet_preference.json", "Claude"))

    if args.model in ("qwen", "all"):
        if not args.dry_run:
            qwen_client = build_qwen_client()
            qwen_model = args.qwen_model
            tasks.append((
                lambda tgt, i1, i2, c=qwen_client, m=qwen_model: call_qwen_triplet(c, m, tgt, i1, i2),
                "qwen_triplet_preference.json",
                "Qwen3",
            ))
        else:
            tasks.append((None, "qwen_triplet_preference.json", "Qwen3"))

    total_stats = {label: {"processed": 0, "failures": 0, "skipped": 0} for _, _, label in tasks}
    cumulative_failures = 0

    for idx, instance_dir in enumerate(instances, 1):
        print(f"\n[{idx}/{len(instances)}] {instance_dir}")

        for call_fn, output_filename, label in tasks:
            print(f"  [{label}] → {output_filename}")
            stats = process_instance(
                instance_dir=instance_dir,
                call_fn=call_fn,
                output_filename=output_filename,
                skip_existing=args.skip_existing,
                dry_run=args.dry_run,
            )
            total_stats[label]["processed"] += stats["processed"]
            total_stats[label]["failures"] += stats["failures"]
            total_stats[label]["skipped"] += stats["skipped"]
            cumulative_failures += stats["failures"]

        if cumulative_failures >= args.max_failures:
            print(f"\nReached max cumulative failures ({args.max_failures}). Stopping early.")
            break

    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    for label, s in total_stats.items():
        print(
            f"  {label}: {s['processed']} judged, "
            f"{s['failures']} failures, {s['skipped']} skipped"
        )
    print("Done.")


if __name__ == "__main__":
    main()
