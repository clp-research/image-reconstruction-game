import os
import re
import yaml
import httpx
from tqdm import tqdm
import matplotlib.pyplot as plt
from openai import OpenAI
from templates import easy_dict, coder_dict, hard_dict
import numpy as np


class ContextualGenerator:
    def __init__(self, master_prompt: str, config: dict):
        self.client = OpenAI(
            base_url=config["base_url"],
            api_key=config["api_key"],
            http_client=httpx.Client(verify=False, timeout=httpx.Timeout(60.0)),
        )
        self.model = config["model_name"]
        self.master_prompt = master_prompt
        self.past_summaries = []

    def generate(self, level_prompt: str, temperature: float = 1.4) -> str:
        if self.past_summaries:
            summary_block = "\n".join(f"- {s}" for s in self.past_summaries)
            level_prompt += (
                f"\n\nPreviously generated experiment summaries:\n"
                f"{summary_block}\n\nGenerate a clearly different one."
            )

        messages = [
            {"role": "system", "content": self.master_prompt},
            {"role": "user", "content": level_prompt},
        ]

        out = self.client.chat.completions.create(
            model=self.model,
            temperature=temperature,
            messages=messages,
        )

        return out.choices[0].message.content.strip()

    def add_summary(self, text: str):
        self.past_summaries.append(text)


def extract_summary(text: str) -> str:
    patterns = [
        r"<SUMMARY>([\s\S]*?)</SUMMARY>",  # standard
        r"<SUMMARY>([\s\S]*?)<SUMMARY>",  # chiusura uguale ad apertura
        r"<SUMMARY>([\s\S]*)",  # solo apertura
    ]

    for p in patterns:
        match = re.search(p, text)
        if match:
            return match.group(1).strip()

    raise ValueError("SUMMARY not found")


def generate_code(config: dict, system_prompt: str, description: str) -> str:
    client = OpenAI(
        base_url=config["base_url"],
        api_key=config["api_key"],
        http_client=httpx.Client(verify=False, timeout=httpx.Timeout(60.0)),
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": description},
    ]

    out = client.chat.completions.create(
        model=config["model_name"],
        temperature=0,
        messages=messages,
    )

    return out.choices[0].message.content.strip()


def generate_experiments(config: dict):
    cats = config["categories"]
    levels = config["levels"]
    n = config["n"]
    out_path = config["output_path"]

    for cat in cats:
        for level in levels:
            print(f"Generating {level} experiments for {cat}")
            desc_master = easy_dict[cat]
            code_master = coder_dict[cat]

            desc_model = ContextualGenerator(desc_master, config)

            for i in tqdm(range(n)):
                while True:
                    try:
                        level_prompt = (
                            easy_dict[cat] if level == "easy" else hard_dict[cat]
                        )

                        description = desc_model.generate(level_prompt)

                        summary = extract_summary(description)
                        desc_model.add_summary(summary)

                        base_path = f"{out_path}/{cat}/{level}/experiment_{i}"
                        os.makedirs(base_path, exist_ok=True)

                        image_path = f"{base_path}/image.jpeg"
                        description_path = f"{base_path}/description.txt"
                        code_path = f"{base_path}/code.py"

                        coder_prompt = code_master.replace("{PATH}", image_path)
                        raw_code = generate_code(config, coder_prompt, description)
                        code = re.findall(r"<CODE>([\s\S]*?)</CODE>", raw_code)[0]

                        with open(description_path, "w") as f:
                            f.write(description)

                        with open(code_path, "w") as f:
                            f.write(code)

                        plt.close("all")
                        break

                    except Exception as e:
                        print("Retrying:", e)


if __name__ == "__main__":
    with open("gen_config.yaml", "r") as f:
        full_conf = yaml.safe_load(f)

    model_conf = full_conf["gpt-5.2"]

    config = {
        "model_name": model_conf["m_name"],
        "api_key": model_conf["a_key"],
        "base_url": model_conf["b_url"],
        "categories": [
            "functions",
            "geometry",
            "bar_charts",
            "line_charts",
            "pie_charts",
        ],
        "levels": ["easy", "hard"],
        "n": 20,
        "output_path": "resources_data",
    }

    generate_experiments(config)
