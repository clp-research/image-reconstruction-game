from clemcore.clemgame import Player
from clemcore import backends
import text_to_image
from PIL import Image
from typing import Dict

import re
import logging
from retry import retry

logger = logging.getLogger(__name__)


class Describer(Player):
    """
    Describer player class. The player must provide accurate image descriptions and evaluate generated results
    """

    def __init__(self, model: backends.Model):
        super().__init__(model)

    def _custom_response(self, context):
        return "<THOUGHT PROCESS> The reconstruction is quite accurate, but the animal position is completely wrong. <DESCRIPTION> A dog and a cat are running in a field. The dog is on the left side of the image, the cat on the right."


class Generator(Player):
    """
    Generator player class. The player is a text-to-image model that generates images based on a description provided by the Describer.
    """

    def __init__(self, model: backends.Model):
        super().__init__(model)
        self.path_pattern = "<PATH>\s*(?P<path>.*?)\s*<DESCRIPTION>\s*(?P<description>.*)"  # Regex pattern used to extract save path from context

    def __call__(self, context: Dict, memorize: bool = True) -> str:
        """Generates a response to the given context message.

        This is the primary method for turning a user message into a player reply.
        It uses the appropriate backend (custom, human, or model) and optionally
        updates internal memory and logs the interaction.

        Args:
            context: A dictionary representing the latest user input (`role='user'`).
            memorize: Whether to store the context and response in memory.

        Returns:
            The textual response produced by the player.
        """
        response_obj = {}
        try:
            _, response_obj, response_text = self._custom_response(context)
        except Exception as e:
            logger.error(f"Generation failed after retries: {e}")
            response_text = "FAILED_TO_GENERATE"

        # Handle the case where response_obj is returned as a string rather than a dictionary
        if not isinstance(response_obj, dict):
            response_obj = {"raw_output": response_obj}

        response_object = response_obj
        response_object["clem_player"] = {"response": response_text, "model_name": self.model.name}
        
        metadata = dict(prompt=context, response_object=response_object)

        self.perceive_response(response_text, memorize=memorize, metadata=metadata)
        return response_text
    @retry(tries=3, delay=10, logger=logger)
    def _custom_response(self, context):
        """
        Extracts constraints and generates the image.
        """
        # Check if we have the new structured context (dict)
        content = context["content"]
        # Handle potential double-nesting by clemcore
        if (
            isinstance(content, dict)
            and "content" in content
            and "messages" not in content
        ):
            content = content["content"]

        # New Logic: structured context
        if isinstance(content, dict) and "messages" in content:
            messages = content["messages"]
            previous_image = content.get("previous_image")
            save_path = content.get("save_path")

            # Get model_id from spec or name
            model_name = getattr(self.model.model_spec, "model_id", self.model.name)

            # Call the unified generator
            prompt_obj, response_obj, image_bytes = text_to_image.generate_image(
                previous_image, messages, model_name
            )

            if image_bytes:
                with open(save_path, "wb") as f:
                    f.write(image_bytes)
                return prompt_obj, response_obj, save_path
            else:
                return prompt_obj, response_obj, "FAILED_TO_GENERATE"

        # Fallback: Old Logic (String parsing) if context is not updated yet
        path_and_prompt = str(content)
        match = re.compile(self.path_pattern, re.DOTALL).match(path_and_prompt)
        if match:
            prompt = match.group("description")
            path = match.group("path")
            model_name = getattr(self.model.model_spec, "model_id", self.model.name)

            # For fallback, we synthesize a message history
            messages = [{"role": "user", "content": prompt}]
            prompt_obj, response_obj, image_bytes = text_to_image.generate_image(
                None, messages, model_name
            )

            if image_bytes:
                with open(path, "wb") as f:
                    f.write(image_bytes)
                return prompt_obj, response_obj, path

        return {}, {}, "ERROR_INVALID_CONTEXT"
  