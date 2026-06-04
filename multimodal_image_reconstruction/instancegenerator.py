import os
import json
import random
from PIL import Image, ImageDraw
import math
import csv
import string
import logging


from clemcore.clemgame import GameInstanceGenerator
from localization_utils import MULTILINGUAL_PATTERNS

# initialize logging:
logger = logging.getLogger(__name__)


GAME_NAME = "image_recon_multimodal"
# we will create 10 instances for each experiment
N_INSTANCES = 10
MAX_TURNS = 10  # maximum number of turns in a game instance
N_EXPERIMENTS = 1  # number of experiments pro type of experiment
SEED = 50  # for reproducibility. v.1.0 -- 42, v.1.1 -- 50
W, H = 512, 512  # width and height of the generated abstract art images
BASE_EXPERIMENT_TYPES = [
    "Visual_Genome",
    "Simple_Shapes",
    "Functions",
    "Geometry",
    "Bar_Graph",
    "Line_Graph",
    "Pie_Graph",
]
EXPERIMENT_LEVELS = ["easy", "hard"]

vg_easy_path = "resources/images/visual_genome/image_data_easy.json"
vg_hard_path = "resources/images/visual_genome/image_data_hard.json"

with open(vg_easy_path, "r") as f:
    vg_easy = json.load(f)
with open(vg_hard_path, "r") as f:
    vg_hard = json.load(f)
"""'''
- Write a class that inherits from ```GameInstanceGenerator```.
- You must implement the ```on_generate``` method, which should call ```self.add_experiment()``` to add experiments and ```self.add_game_instance()``` to add instances. Populate the game instance with keys and values.
- ```GameInstanceGenerator``` has methods to load various files inside the game directory, for example ```self.load_template()``` and  ```self.load_file()```.
- In ```'__main__'```, call ```FirstLastGameInstanceGenerator().generate()```.
- Set a random seed if your generation relies on randomness; when you need new instances, change the random seed.

An ideal clemgame instance generation allows creating varied new sets of instances by simply running `instancegenerator.py` with a new seed value.
"""


class ImageReconGameInstanceGenerator(GameInstanceGenerator):
    def __init__(self):
        # always do this to initialise GameInstanceGenerator
        super().__init__(os.path.dirname(__file__))
        self.lang = None

    # define on_generate, a mandatory method
    def on_generate(self, seed: int, **kwargs):
        self.lang = kwargs["lang"]
        # get the prompts for player a and player b

        description_pattern = r"<THOUGHT PROCESS>\s*(?P<thought_process>.*?)\n*<DESCRIPTION>\s*(?P<description>.*)"
        done_pattern = (
            r"(?:<THOUGHT PROCESS>\s*(?P<thought_process>.*?)\s*)?<DONE>\s*(?P<done>.*)"
        )
        description_pattern_no_thought = r"^<DESCRIPTION>(?P<description>.*)$"
        done_pattern_no_thought = "^<DONE>.*$"
        # Experiments count
        count = 0

        # adapt the patterns to the current language
        description_pattern = description_pattern.replace(
            "THOUGHT PROCESS", MULTILINGUAL_PATTERNS[self.lang]["thought_process_tag"]
        )
        done_pattern = done_pattern.replace(
            "THOUGHT PROCESS", MULTILINGUAL_PATTERNS[self.lang]["thought_process_tag"]
        )
        description_pattern = description_pattern.replace(
            "DESCRIPTION", MULTILINGUAL_PATTERNS[self.lang]["description_tag"]
        )
        done_pattern = done_pattern.replace(
            "DONE", MULTILINGUAL_PATTERNS[self.lang]["done_tag"]
        )

        # PROMPT_VARIANTS = ["original", "short"]
        PROMPT_VARIANTS = ["short_no_thought"]
        n_tokens_short = 10

        for variant in PROMPT_VARIANTS:
            prompt_player_a = self.load_template(
                f"resources/initial_prompts/{self.lang}/initial_describer_{variant}"
            )
            second_prompt_player_a = self.load_template(
                f"resources/initial_prompts/{self.lang}/second_describer_{variant}"
            )
            third_prompt_player_a = self.load_template(
                f"resources/initial_prompts/{self.lang}/third_describer_{variant}"
            )

            if "short" in variant:
                prompt_player_a = prompt_player_a.replace(
                    "{LENGTH}", str(n_tokens_short)
                )
                second_prompt_player_a = second_prompt_player_a.replace(
                    "{LENGTH}", str(n_tokens_short)
                )
                third_prompt_player_a = third_prompt_player_a.replace(
                    "{LENGTH}", str(n_tokens_short)
                )

            for exp_type in BASE_EXPERIMENT_TYPES:
                for level in EXPERIMENT_LEVELS:
                    for exp_number in range(N_EXPERIMENTS):

                        exp_name = f"{exp_type}_{level}_{exp_number}_{variant}_{str(n_tokens_short)}"
                        experiment = self.add_experiment(exp_name)
                        experiment["max_turns"] = MAX_TURNS
                        experiment["language"] = self.lang
                        global SEED
                        SEED = SEED + 1
                        random.seed(SEED)

                        images = self.sample_images(
                            exp_type, level, n_samples=N_INSTANCES
                        )
                        # build N_INSTANCES instances for each experiment
                        for game_id in range(N_INSTANCES):
                            # set the parameters
                            instance = self.add_game_instance(experiment, game_id)
                            # populate the game instance with its parameters
                            instance["game_id"] = game_id
                            instance["initial_image"] = images[game_id]
                            instance["initial_prompt"] = prompt_player_a
                            instance["update_prompt"] = second_prompt_player_a
                            instance["third_prompt"] = third_prompt_player_a
                            instance["prompt_variant"] = variant
                            instance["description_pattern"] = (
                                description_pattern_no_thought
                                if "no_thought" in variant
                                else description_pattern
                            )
                            instance["done_pattern"] = (
                                done_pattern_no_thought
                                if "no_thought" in variant
                                else done_pattern
                            )
                            instance["max_turns"] = MAX_TURNS
                            instance["experiment_id"] = exp_type
                            instance["complete_id"] = exp_name
                            instance["max_desc_tokens"] = n_tokens_short
                            instance["no_thought"] = (
                                True if "no_thought" in variant else False
                            )
                        count += 1

    def sample_images(self, exp_type, level, n_samples):
        if exp_type == "Simple_Shapes":
            directory = "resources/images/simple_shapes/" + str(level)
        elif exp_type == "Functions":
            directory = "resources/images/functions/" + str(level)
        elif exp_type == "Geometry":
            directory = "resources/images/geometry/" + str(level)
        elif exp_type == "Bar_Graph":
            directory = "resources/images/bar_charts/" + str(level)
        elif exp_type == "Line_Graph":
            directory = "resources/images/line_charts/" + str(level)
        elif exp_type == "Pie_Graph":
            directory = "resources/images/pie_charts/" + str(level)
        if exp_type == "Visual_Genome":
            if level == "easy":
                indexes = random.sample(range(len(vg_easy)), k=n_samples)
                return [vg_easy[ind]["url"] for ind in indexes]
            elif level == "hard":
                indexes = random.sample(range(len(vg_hard)), k=n_samples)
                return [vg_hard[ind]["url"] for ind in indexes]

        files = [
            f
            for f in os.listdir(directory)
            if os.path.isfile(os.path.join(directory, f))
        ]
        sampled_files = random.sample(files, k=n_samples)
        paths = [os.path.join(directory, f) for f in sampled_files]
        return paths


if __name__ == "__main__":
    random.seed(SEED)
    for lang in ["en"]:  # ["en", "it"]:
        # filename = f"instances_{lang}.json"
        filename = "instances.json"
        ImageReconGameInstanceGenerator().generate(
            seed=SEED, filename=filename, lang=lang
        )
