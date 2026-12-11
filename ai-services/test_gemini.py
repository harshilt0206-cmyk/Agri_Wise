
from gemini_service import analyze_crop_image

image_path = r"C:\Users\harsh\Downloads\tomotodisease2.jpg"

prompt = """
You are an agricultural crop disease analysis assistant.

Analyse this tomato leaf image.

Return:
1. Visible symptoms.
2. Possible diseases (maximum 3).
3. Confidence level.
4. Severity: low, moderate, high or uncertain.
5. Possible alternative causes.
6. Recommended immediate non-chemical precautions.

Do not claim a confirmed diagnosis.
Do not invent pesticide names or dosages.
If the image is unclear, say so.
"""

try:
    print("Connecting to Gemini Vision API...")

    result = analyze_crop_image(prompt, image_path)

    print("\n========== GEMINI ANALYSIS ==========")
    print(result)
    print("\n========== TEST SUCCESSFUL ==========")

except Exception as error:
    print("\nGEMINI API ERROR:")
    print(error)
