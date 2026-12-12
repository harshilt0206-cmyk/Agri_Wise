
import os
import time
import mimetypes
from pathlib import Path

from dotenv import load_dotenv
from google import genai

# ============================================================
# 1. LOAD API KEY (SAFELY WITHOUT CRASHING AT IMPORT TIME)
# ============================================================

ENV_PATH = Path(__file__).resolve().parent / ".env"
load_dotenv(ENV_PATH)

API_KEY = (os.getenv("GEMINI_API_KEY") or "").strip()
MODEL = "gemini-3.5-flash-lite"
MAX_ATTEMPTS = 3

client = genai.Client(api_key=API_KEY) if API_KEY else None


def is_gemini_available() -> bool:
    """Return True when a Gemini API key and client are configured."""
    return client is not None and bool(API_KEY)


def _call_gemini_with_retry(contents, temperature=0.1, max_output_tokens=1500):
    if not is_gemini_available():
        raise RuntimeError(
            "GEMINI_API_KEY is missing. Configure it in ai-services/.env."
        )

    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=contents,
                config=genai.types.GenerateContentConfig(
                    temperature=temperature,
                    max_output_tokens=max_output_tokens,
                ),
            )
            if not response.text:
                raise ValueError("Gemini returned an empty response.")
            return response.text
        except Exception as error:
            status_code = getattr(error, "code", None)
            retryable_codes = [429, 500, 502, 503, 504]
            if status_code in retryable_codes and attempt < MAX_ATTEMPTS:
                wait_time = 2 ** attempt
                time.sleep(wait_time)
            else:
                raise RuntimeError(
                    f"Gemini API failed after {attempt} attempt(s): {error}"
                ) from error

    raise RuntimeError("Gemini could not complete the request.")


def generate_text(prompt: str, temperature: float = 0.2, max_output_tokens: int = 1500) -> str:
    """Generate structured or explanatory text using the configured Gemini Flash model."""
    return _call_gemini_with_retry(
        contents=[prompt],
        temperature=temperature,
        max_output_tokens=max_output_tokens,
    )


# ============================================================
# 2. ANALYSE CROP / LAND IMAGES (UP TO 3)
# ============================================================

def analyze_crop_image(prompt, image_paths):

    # Accept either one image path or a list.
    if isinstance(image_paths, (str, Path)):
        image_paths = [str(image_paths)]
    else:
        image_paths = [str(p) for p in image_paths]

    if not image_paths or len(image_paths) > 3:
        raise ValueError(
            "Please provide between 1 and 3 images."
        )

    contents = [prompt]

    # Load all uploaded images.
    for image_path in image_paths:

        if not os.path.exists(image_path):
            raise FileNotFoundError(
                f"Image not found: {image_path}"
            )

        mime_type, _ = mimetypes.guess_type(image_path)

        if mime_type not in [
            "image/jpeg",
            "image/png",
            "image/webp",
            "image/gif"
        ]:
            raise ValueError(
                f"Unsupported image format: {image_path}"
            )

        with open(image_path, "rb") as image_file:
            image_bytes = image_file.read()

        image_part = genai.types.Part.from_bytes(
            data=image_bytes,
            mime_type=mime_type
        )

        contents.append(image_part)

    return _call_gemini_with_retry(
        contents=contents,
        temperature=0.1,
        max_output_tokens=1400,
    )


# ============================================================
# 3. CONNECTION TEST
# ============================================================

if __name__ == "__main__":

    print("AgriWise Gemini Vision Service")
    print("Model:", MODEL)
    print("Configured:", is_gemini_available())
