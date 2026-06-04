import os
import requests
import json
import base64
from io import BytesIO
from PIL import Image
from openai import OpenAI
import re  # Added regex import which was missing in scope


# IP BYPASS#
import requests
import socket
from requests.adapters import HTTPAdapter
from urllib3.poolmanager import PoolManager


class SourceIPAdapter(HTTPAdapter):
    def __init__(self, source_ip, **kwargs):
        self.source_ip = source_ip
        super().__init__(**kwargs)

    def init_poolmanager(self, *args, **kwargs):
        kwargs["source_address"] = (self.source_ip, 0)
        return super().init_poolmanager(*args, **kwargs)


# IP locale (NON VPN)
LOCAL_IP = "192.168.0.35"  # <-- cambia con il tuo

session = requests.Session()
session.mount("https://", SourceIPAdapter(LOCAL_IP))


# -------------------------
# Configuration & Supported Models
# -------------------------

# Environment Variables
OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
OPENAI_ORG_ID = os.environ.get("OPENAI_ORG_ID")

# Azure OpenAI Environment

with open("key.json", "r") as f:
    config = json.load(f)

AZURE_OPENAI_BASE = config["openaiazure"]["base_url"]
AZURE_OPENAI_KEY = config["openaiazure"]["api_key"]
AZURE_OPENAI_API_VERSION = "2024-12-01-preview"
# Fallback: Load from key.json if not in env
if not OPENROUTER_API_KEY or not OPENAI_API_KEY or not AZURE_OPENAI_KEY:
    try:
        key_path = os.path.join(os.path.dirname(__file__), "key.json")
        with open(key_path, "r") as f:
            keys = json.load(f)
            if (
                not OPENROUTER_API_KEY
                and "openrouter" in keys
                and "api_key" in keys["openrouter"]
            ):
                OPENROUTER_API_KEY = keys["openrouter"]["api_key"]
                print(f"   🔑 Loaded OpenRouter key from {key_path}")
            if not OPENAI_API_KEY and "openai" in keys and "api_key" in keys["openai"]:
                OPENAI_API_KEY = keys["openai"]["api_key"]
            if (
                not AZURE_OPENAI_KEY
                and "azure_openai" in keys
                and "api_key" in keys["azure_openai"]
            ):
                AZURE_OPENAI_KEY = keys["azure_openai"]["api_key"]
    except Exception as e:
        print(f"   ⚠️ Failed to load key.json: {e}")

# Check for keys
if not OPENROUTER_API_KEY:
    print("⚠️  Warning: OPENROUTER_API_KEY not found in environment or key.json.")
if not OPENAI_API_KEY:
    print("⚠️  Warning: OPENAI_API_KEY not found in environment.")
if not AZURE_OPENAI_KEY:
    print("⚠️  Warning: AZURE_OPENAI_KEY not found in environment.")

# Map models to their backend handling strategy
SUPPORTED_MODELS = {
    # OpenRouter Models (Multimodal / Chat Completion API)
    "black-forest-labs/flux.2-klein-4b": "openrouter_chat",
    "black-forest-labs/flux.2-pro": "openrouter_chat",
    "google/gemini-3-pro-image-preview": "openrouter_chat",
    "google/gemini-3-pro-preview": "openrouter_chat",
    "google/gemini-3.1-flash-image-preview": "openrouter_chat",
    # OpenAI Direct Models (Images API)
    "dall-e-3": "openai_direct",
    # Azure OpenAI Models
    "gpt-image-1": "openai_azure",
    "gpt-5.2": "openai_azure",
    "gpt-image-1.5": "openai_azure",
}
# Initialize OpenAI Client (Only if key exists)
openai_client = None
if OPENAI_API_KEY:
    openai_client = OpenAI(api_key=OPENAI_API_KEY, organization=OPENAI_ORG_ID)

# Initialize Azure client
azure_openai_client = None

if AZURE_OPENAI_KEY and AZURE_OPENAI_BASE:
    azure_openai_client = OpenAI(
        api_key=AZURE_OPENAI_KEY,
        base_url="https://clembench-foundry.openai.azure.com/openai/v1/",
    )

# -------------------------
# Helper Functions
# -------------------------


def convert_image_for_openai_edit(image_bytes):
    """
    Prepares image bytes for OpenAI 'edits' endpoint:
    RGBA, PNG, <4MB, Square.
    """
    img = Image.open(BytesIO(image_bytes))
    img = img.convert("RGBA")  # Ensure transparency layer exists
    output = BytesIO()
    img.save(output, format="PNG")
    output.seek(0)
    return output


def encode_image_to_base64_url(image_path):
    """
    Reads a local image file and converts it to a data URI string.
    Required for passing images into OpenRouter/Gemini chat history.
    """
    with open(image_path, "rb") as image_file:
        encoded_string = base64.b64encode(image_file.read()).decode("utf-8")
    return f"data:image/png;base64,{encoded_string}"


def extract_latest_prompt(messages):
    """
    Extracts the text content of the last user message from the messages list.
    """
    for msg in reversed(messages):
        if msg["role"] == "user":
            content = msg["content"]
            if isinstance(content, str):
                return content
            elif isinstance(content, list):
                # Handle multimodal content blocks, find the text part
                for block in content:
                    if isinstance(block, dict) and block.get("type") == "text":
                        return block.get("text", "")
    return "Image generation request"


# -------------------------
# Backend Implementations
# -------------------------


def _generate_via_openai_direct(prompt_text, model_id, previous_image_path=None):
    """
    Handles generation using the official OpenAI Python Client.
    Uses 'images.generate' for fresh images and 'images.edit' for refinements.
    """
    if not openai_client:
        raise RuntimeError("OpenAI Client not initialized (Missing Key).")

    # CASE A: Fresh Generation (Turn 1)
    if not previous_image_path:
        print(f"   🎨 [OpenAI Direct] Generating fresh image: '{prompt_text[:40]}...'")

        # If gpt-image-1.5 is edit-only in your context, fallback to dall-e-3 for creation.
        # Otherwise, assume it supports generation.
        model_to_use = "dall-e-3" if model_id == "gpt-image-1.5" else model_id

        try:
            response = openai_client.images.generate(
                model=model_to_use,
                prompt=prompt_text,
                size="1024x1024",
                response_format="b64_json",
            )
            b64_data = response.data[0].b64_json
            response_obj = (
                response.model_dump()
                if hasattr(response, "model_dump")
                else str(response)
            )
            return prompt_text, response_obj, base64.b64decode(b64_data)
        except Exception as e:
            # Fallback if specific model doesn't support generate
            print(
                f"   ⚠️ Generation failed with {model_to_use}, trying fallback. Error: {e}"
            )
            raise e

    # CASE B: Editing / Refinement (Turn 2+)
    else:
        print(
            f"   🎨 [OpenAI Direct] Editing previous image with: '{prompt_text[:40]}...'"
        )

        # Load previous image
        with open(previous_image_path, "rb") as f:
            prev_bytes = f.read()

        # Prepare for API (PNG/RGBA)
        image_stream = convert_image_for_openai_edit(prev_bytes)

        # Call Edit Endpoint
        if model_id == "gpt-image-1.5":
            # New models often remove response_format param and default to b64_json
            response = openai_client.images.edit(
                model=model_id,
                image=("edit.png", image_stream),  # Tuple required for filename
                prompt=prompt_text,
                size="1024x1024",
            )
        else:
            # Standard DALL-E 2 edit
            response = openai_client.images.edit(
                model="dall-e-2",  # Fallback for editing if DALL-E 3 doesn't support it
                image=("edit.png", image_stream),
                prompt=prompt_text,
                size="1024x1024",
                response_format="b64_json",
            )

        b64_data = response.data[0].b64_json
        response_obj = (
            response.model_dump() if hasattr(response, "model_dump") else str(response)
        )
        return prompt_text, response_obj, base64.b64decode(b64_data)


def _generate_via_openai_azure(prompt_text, model_id, previous_image_path=None):
    """
    Handles generation using the official AzureOpenAI Python Client.
    Uses 'images.generate' for fresh images and 'images.edit' for refinements.
    """
    if not azure_openai_client:
        raise RuntimeError("AzureOpenAI Client not initialized (Missing Key).")

    # CASE A: Fresh Generation (Turn 1)
    if not previous_image_path:
        print(f"   🎨 [Azure] Generating fresh image: '{prompt_text[:40]}...'")

        # If gpt-image-1.5 is edit-only in your context, fallback to dall-e-3 for creation.
        # Otherwise, assume it supports generation.
        model_to_use = model_id

        try:
            response = azure_openai_client.images.generate(
                model=model_to_use, prompt=prompt_text, size="1024x1024"
            )
            b64_data = response.data[0].b64_json
            response_obj = (
                response.model_dump()
                if hasattr(response, "model_dump")
                else str(response)
            )
            return prompt_text, response_obj, base64.b64decode(b64_data)
        except Exception as e:
            # Fallback if specific model doesn't support generate
            print(
                f"   ⚠️ Generation failed with {model_to_use}, trying fallback. Error: {e}"
            )
            raise e

    # CASE B: Editing / Refinement (Turn 2+)
    else:
        print(f"   🎨 [Azure] Editing previous image with: '{prompt_text[:40]}...'")

        # Load previous image
        with open(previous_image_path, "rb") as f:
            prev_bytes = f.read()

        # Prepare for API (PNG/RGBA)
        image_stream = convert_image_for_openai_edit(prev_bytes)

        response = azure_openai_client.images.edit(
            model=model_id,
            image=("edit.png", image_stream),
            prompt=prompt_text,
            size="1024x1024",
        )

        b64_data = response.data[0].b64_json
        response_obj = (
            response.model_dump() if hasattr(response, "model_dump") else str(response)
        )
        return prompt_text, response_obj, base64.b64decode(b64_data)


def _generate_via_openrouter(messages, model_id, previous_image_path=None):
    """
    Handles generation via OpenRouter Chat Completions API (using requests).
    Injects previous image into messages for context/img2img.
    """
    print(f"   🍌 [OpenRouter] Requesting generation model={model_id}...")

    # 1. Prepare Messages
    # If we have a previous image, we need to modify the LAST message to include it.
    final_messages = [m.copy() for m in messages]

    if previous_image_path:
        print("   📎 Injecting previous image into request for context...")
        last_msg = final_messages[-1]
        text_prompt = extract_latest_prompt([last_msg])

        # Convert local file to Data URI
        img_data_uri = encode_image_to_base64_url(previous_image_path)

        # Construct Multimodal Block
        new_content = [
            {"type": "text", "text": text_prompt},
            {"type": "image_url", "image_url": {"url": img_data_uri}},
        ]
        last_msg["content"] = new_content

    # 2. Determine Modalities (Flux is usually strict)
    modalities = ["text", "image"]
    if "flux" in model_id.lower():
        modalities = ["image"]

    # 3. Make Request
    payload = {
        "model": model_id,
        "messages": final_messages,
        "modalities": modalities,
    }

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost",
        "X-Title": "Python Script Integration",
    }

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers=headers,
        json=payload,
        timeout=120,
    )

    if response.status_code != 200:
        raise RuntimeError(f"OpenRouter API Error: {response.text}")

    result = response.json()

    # 4. Extract Image URL/B64 from Response
    raw_image_data = None

    # Logic to find image in potentially different locations
    if "choices" in result and len(result["choices"]) > 0:
        message = result["choices"][0]["message"]

        # A. Check dedicated 'images' field (Flux/Gemini standard on OR)
        if "images" in message and message["images"]:
            # FIX: OpenRouter sometimes returns list of strings OR list of objects
            raw_image_data = message["images"][0]

        # B. Check content blocks
        elif "content" in message and isinstance(message["content"], list):
            for block in message["content"]:
                if block.get("type") == "image_url":
                    raw_image_data = block["image_url"]["url"]
                    break

        # C. Check Markdown in text
        elif "content" in message and isinstance(message["content"], str):
            match = re.search(r"!\[.*?\]\((.*?)\)", message["content"])
            if match:
                raw_image_data = match.group(1)

    if not raw_image_data:
        print(
            f"   ❌ No image found in OpenRouter response: {json.dumps(result)[:200]}..."
        )
        return None

    # --- FIX START: Sanitize raw_image_data ---
    # Sometimes raw_image_data is a dict like {'url': '...', ...} instead of a string
    final_url = ""

    if isinstance(raw_image_data, dict):
        # Try to find 'url' key
        if "url" in raw_image_data:
            final_url = raw_image_data["url"]
        elif "image_url" in raw_image_data:
            # Recursive check if nested
            if isinstance(raw_image_data["image_url"], dict):
                final_url = raw_image_data["image_url"].get("url", "")
            else:
                final_url = raw_image_data["image_url"]
    elif isinstance(raw_image_data, str):
        final_url = raw_image_data
    else:
        print(f"   ❌ Unexpected image data type: {type(raw_image_data)}")
        return payload, result, None
    # --- FIX END ---

    # 5. Download/Decode Image Bytes
    if final_url.startswith("data:image"):
        # Base64 Data URI
        try:
            _, encoded = final_url.split(",", 1)
            return payload, result, base64.b64decode(encoded)
        except Exception as e:
            print(f"   ❌ Failed to decode Base64: {e}")
            return payload, result, None
    elif final_url.startswith("http"):
        # Standard URL
        try:
            img_resp = requests.get(final_url)
            return payload, result, img_resp.content
        except Exception as e:
            print(f"   ❌ Failed to download image URL: {e}")
            return payload, result, None
    else:
        print(f"   ❌ Invalid URL format: {final_url[:50]}...")
        return payload, result, None


# -------------------------
# MAIN DISPATCHER FUNCTION
# -------------------------


def generate_image(previous_image_path, messages, model_id):
    """
    Unified entry point for image generation.
    """
    if model_id not in SUPPORTED_MODELS:
        raise ValueError(f"Model '{model_id}' is not in the supported configuration.")

    backend = SUPPORTED_MODELS[model_id]
    prompt_text = extract_latest_prompt(messages)

    if backend == "openai_direct":
        return _generate_via_openai_direct(prompt_text, model_id, previous_image_path)
    elif backend == "openai_azure":
        return _generate_via_openai_azure(prompt_text, model_id, previous_image_path)
    elif backend == "openrouter_chat":
        return _generate_via_openrouter(messages, model_id, previous_image_path)
    else:
        raise ValueError(f"Unknown backend type: {backend}")


# -------------------------
# Test Script
# -------------------------

if __name__ == "__main__":
    print("🚀 Starting Unified Image Gen Test...")

    turns_prompts = [
        "Draw a cute, round robot standing in a garden.",  # Turn 1
        "Make the robot rusty and old.",  # Turn 2 (Edit)
        "Give the robot a red balloon to hold.",  # Turn 3 (Edit)
    ]

    # Pick one OpenRouter model and one OpenAI model to test
    models_to_test = [
        "google/gemini-3-pro-image-preview",
        # "black-forest-labs/flux.2-pro",
        # "gpt-image-1.5"
    ]

    for model_id in models_to_test:
        print(f"\n\n{'=' * 60}")
        print(f"🧪 Testing Model: {model_id}")
        print(f"{'=' * 60}")

        messages_history = []
        last_image_filename = None

        for i, prompt in enumerate(turns_prompts):
            turn_num = i + 1
            print(f"\n--- Turn {turn_num}: {prompt} ---")

            # Add to history
            messages_history.append({"role": "user", "content": prompt})

            try:
                # CALL THE FUNCTION
                prompt_obj, response_obj, image_bytes = generate_image(
                    previous_image_path=last_image_filename,
                    messages=messages_history,
                    model_id=model_id,
                )

                if image_bytes:
                    # Save Image
                    clean_name = model_id.split("/")[-1]
                    filename = f"out_{clean_name}_turn_{turn_num}.png"

                    with open(filename, "wb") as f:
                        f.write(image_bytes)

                    print(f"   ✅ Image saved to: {filename}")
                    last_image_filename = filename  # Update state for next turn

                    # Add dummy assistant response to history to keep it valid for chat models
                    messages_history.append(
                        {"role": "assistant", "content": "Image generated."}
                    )
                else:
                    print("   ⚠️ No image bytes returned.")
                    break

            except Exception as e:
                print(f"   ❌ Error in sequence: {e}")
                import traceback

                traceback.print_exc()
                break
