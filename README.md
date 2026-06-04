# Multimodal Image Reconstruction

Code for the paper [Hakimov, S., D’Agostini, M., Samodelkin, I., Schlangen D. (2026). *The Image Reconstruction Game: Drawing Common Ground Through Iterative Multimodal Dialogue*.](https://arxiv.org/abs/2606.01901).

## 1. Game description

The GameMaster shows a target image to the Describer (Player A). The Describer produces a text description and sends it to the Generator (Player B), which uses a text-to-image model (Flux 2 via OpenRouter) to generate an image. The Describer then compares the generated image to the original and either accepts it (ending the game with `<DONE>`) or requests changes in a new description. The game runs for up to 10 rounds.

## 2. Install requirements

```bash
pip install -r requirements.txt
```

Running the game requires an [OpenRouter](https://openrouter.ai) API key for image generation. Export it before running:

```bash
export OPENROUTER_API_KEY="sk-..."
```

## 3. How to translate to other languages

To add a new language, two edits are needed:

1. Under `resources/initial_prompts/`, create a subfolder named with the language’s ISO code and translate the initial prompts. Make sure to translate the `<tags>` that the Describer uses to start its messages.
2. In `localization_utils.py` (main folder), add an entry for the new language describing how those tags were translated.

## 4. Run the game

Execute the following from inside the `multimodal_image_reconstruction` folder:

```bash
clem run -g multimodal_image_reconstruction -m "EVALUATED_MODEL" -l 1000
```

Replace `EVALUATED_MODEL` with the model name you want to evaluate. The `-l 1000` flag raises the token output limit to 1000; lowering it may cause incomplete outputs and game failures.

## 5. Generate tables and figures

After collecting results, reproduce all paper figures and tables by running:

```bash
python scripts/generate_tables_figures.py
```

Results are expected under `multimodal_image_reconstruction/results/`. Human annotations should be placed in `human_annotations/`. Outputs are written to `tables-figures/`.

To reproduce the token-budget comparison figures (Appendix):

```bash
python scripts/analyze_token_budget.py
```

This script reads from `limited_tokens_new_results/` and `multimodal_image_reconstruction/results/` and writes to `tables-figures/`.
