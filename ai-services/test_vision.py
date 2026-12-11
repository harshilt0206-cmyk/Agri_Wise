
import base64
import json
import os
import urllib.request
import urllib.error

MODEL = "qwen2.5vl:3b"
OLLAMA_URL = "http://127.0.0.1:11434/api/generate"


def analyze_land_image(image_path):

    if not os.path.isfile(image_path):
        print("ERROR: Image not found.")
        return

    with open(image_path, "rb") as file:
        image_data = base64.b64encode(
            file.read()
        ).decode("utf-8")

    prompt = """
You are AgriWise's Visual Farm Assessment Agent.

Carefully analyse this farmland photograph.

Return these sections:

1. Visible land condition.
2. Visible soil colour and apparent surface texture.
3. Presence of rocks, stones or gravel.
4. Visible vegetation, weeds and existing crops.
5. Whether the visible terrain appears flat, sloping or uneven.
6. Signs of waterlogging, dryness or drainage problems.
7. Possible agricultural limitations.
8. Suggestions for what a farmer should inspect next.

IMPORTANT:
- Describe only what is visible.
- Clearly distinguish observation from inference.
- Do not estimate land area or exact boundaries.
- Do not claim exact soil type, pH, NPK or fertility from an image.
- Do not invent measurements.
- If the photograph is unclear, state that.
"""

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "images": [image_data],
        "stream": False
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    print("\nAnalysing farmland photograph...")
    print("Please wait...\n")

    try:
        with urllib.request.urlopen(
            request, timeout=300
        ) as response:

            result = json.loads(
                response.read().decode("utf-8")
            )

        print("\n========== AGRIWISE LAND ANALYSIS ==========\n")
        print(result.get("response", "No response received."))

    except urllib.error.HTTPError as error:
        print("Ollama HTTP error:", error.code)
        print(error.read().decode("utf-8", errors="replace"))

    except Exception as error:
        print("Analysis failed:", error)


if __name__ == "__main__":

    print("AGRIWISE - VISUAL FARM ASSESSMENT")
    print("Vision model:", MODEL)

    image_path = input(
        "\nEnter farmland photograph path: "
    ).strip().strip('"')

    analyze_land_image(image_path)
