import os
from pathlib import Path
from tempfile import NamedTemporaryFile, gettempdir
from urllib.parse import urlparse

import requests
from PIL import Image
import sentencepiece

import torch
import torch.nn.functional as F

from transformers import SiglipProcessor, SiglipVisionModel


def evaluate_siglip(target_path, candidate_path):
    # Model loading
    if torch.cuda.is_available():
        device = torch.device("cuda")
    elif torch.backends.mps.is_available():
        device = torch.device("mps")
    else:
        device = torch.device("cpu")
    processor = SiglipProcessor.from_pretrained("google/siglip-so400m-patch14-224")
    model = (
        SiglipVisionModel.from_pretrained("google/siglip-so400m-patch14-224")
        .to(device)
        .eval()
    )
    # Preprocessing
    target_image = Image.open(target_path).convert("RGB")
    target_inputs = processor(images=target_image, return_tensors="pt").to(device)

    candidate_image = Image.open(candidate_path).convert("RGB")
    candidate_inputs = processor(images=candidate_image, return_tensors="pt").to(device)

    # Features extraction
    with torch.no_grad():
        target_features = model(**target_inputs).pooler_output.squeeze(0)  # [1, 768]
        candidate_features = model(**candidate_inputs).pooler_output.squeeze(
            0
        )  # [1, 768]

    # Similarity computing
    sim = F.cosine_similarity(candidate_features, target_features, dim=0).item()
    return sim


def evaluate(candidate_path, target_path, experiment_name):
    """
    Evaluates the average cosine similarity between images.
    """
    siglip_score = evaluate_siglip(target_path, candidate_path)
    return siglip_score



if torch.cuda.is_available():
    device = torch.device("cuda")
elif torch.backends.mps.is_available():
    device = torch.device("mps")
else:
    device = torch.device("cpu")
