import random
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Try local generator first
try:
    from transformers import pipeline
    local_gen = pipeline("text-generation", model="TinyLlama/TinyLlama-1.1B-Chat-v1.0", truncation=True)
    logger.info("✅ Local AI model TinyLlama loaded successfully.")
except Exception:
    local_gen = None
    logger.warning("⚠️ Could not load TinyLlama. Falling back to rule-based text.")


def generate_ai_description(title: str, brand: str, category: str) -> str:
    """
    Generates creative product descriptions using local model or rule-based templates.
    Works fully offline, no API calls.
    """

    prompt = (
        f"Write a short, elegant marketing description for a {category.lower()} "
        f"named '{title}' from {brand}. Describe its material, purpose, and why it's unique."
    )

    # Try local Hugging Face generator
    if local_gen:
        try:
            text = local_gen(prompt, max_new_tokens=60, temperature=0.7)[0]["generated_text"]
            # Clean text
            text = text.replace("\n", " ").split(".")
            desc = ". ".join(text[:2]).strip() + "."
            return desc
        except Exception as e:
            logger.warning(f"⚠️ Local model generation failed: {e}")

    # Final fallback — rule-based generation
    adjectives = ["elegant", "modern", "rustic", "versatile", "sturdy", "comfortable"]
    uses = [
        "perfect for cozy living rooms",
        "ideal for minimalistic homes",
        "crafted for long-lasting durability",
        "a stylish addition to any interior",
        "designed to combine comfort and aesthetics",
    ]
    return (
        f"{brand} introduces a {random.choice(adjectives)} {category.lower()} titled '{title}'. "
        f"It’s {random.choice(uses)}, making it a must-have for your home."
    )
