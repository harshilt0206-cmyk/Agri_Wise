import os
import mimetypes
from pathlib import Path
from dotenv import load_dotenv
from google import genai

def analyze_crop_image(prompt, image_paths):
    """Send one to three local crop images together with the prompt to Gemini."""
    load_dotenv(Path(__file__).resolve().parent / ".env")
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is missing. Add it to ai-services/.env (never upload that file).")

    if isinstance(image_paths, (str, Path)):
        image_paths = [str(image_paths)]
    if not image_paths or len(image_paths) > 3:
        raise ValueError("Please provide between 1 and 3 crop images.")

    client = genai.Client(api_key=api_key)
    model = os.getenv("GEMINI_VISION_MODEL", "gemini-3.5-flash-lite")
    contents = [prompt]

    for image_path in image_paths:
        path = Path(image_path)
        if not path.is_file():
            raise FileNotFoundError(f"Image not found: {path.name}")
        mime_type, _ = mimetypes.guess_type(str(path))
        if mime_type not in {"image/jpeg", "image/png", "image/webp"}:
            raise ValueError(f"Unsupported image format: {path.suffix}")
        with path.open("rb") as image_file:
            contents.append(genai.types.Part.from_bytes(
                data=image_file.read(), mime_type=mime_type
            ))

    response = client.models.generate_content(
        model=model,
        contents=contents,
        config=genai.types.GenerateContentConfig(
            temperature=0.1,
            max_output_tokens=1800
        )
    )
    if not getattr(response, "text", None):
        raise RuntimeError("Gemini returned an empty response.")
    return response.text
