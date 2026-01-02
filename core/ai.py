import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from config.config import GEMINI_API_KEY

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)

# Fallback model list (AMAN)
MODEL_CANDIDATES = [
    "gemini-2.5-flash",
    "gemini-1.5-flash",
    "gemini-1.5-pro",
    "gemini-pro",
    "models/gemini-2.5-flash",
    "models/gemini-1.5-flash",
    "models/gemini-1.5-pro",
]

_model = None
_model_name = None


def initialize_model():
    global _model, _model_name

    try:
        available_models = []
        try:
            for m in genai.list_models():
                available_models.append(m.name)
        except Exception:
            pass

        for name in MODEL_CANDIDATES:
            try:
                # Skip if model list exists and model not in it
                if available_models and name not in available_models:
                    continue

                model = genai.GenerativeModel(name)
                model.generate_content("ping")  # test call

                _model = model
                _model_name = name
                print(f"[AI] Gemini model ready: {_model_name}")
                return

            except Exception as e:
                print(f"[AI] Model failed {name}: {e}")

        print("[AI] No Gemini model available")

    except Exception as e:
        print(f"[AI] Gemini init error: {e}")


def analyze(fish_name: str, rarity: str) -> str:
    global _model

    if _model is None:
        initialize_model()

    if _model is None:
        return "AI analysis unavailable."

    prompt = f"""
You are a fishing game analyst.
Fish caught: {fish_name}
Rarity: {rarity}

Give a short fun insight (1-2 sentences).
"""

    try:
        response = _model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"AI error: {e}"
