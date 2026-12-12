
from pathlib import Path
import base64
import json
import os
import re
import tempfile
import urllib.request
import pymupdf

from gemini_service import analyze_crop_image, is_gemini_available


# ============================================================
# AGRIWISE - SOIL REPORT PROCESSING
# Agent 1 foundation: PDF extraction and soil analysis
# ============================================================

SOIL_PARAMETERS = {
    "ph": {
        "labels": ["Soil Reaction (pH)", "Soil Reaction", "pH"],
        "unit": "pH"
    },
    "electrical_conductivity": {
        "labels": ["Electrical Conductivity (EC)", "Electrical Conductivity", "EC"],
        "unit": "dS/m"
    },
    "organic_carbon": {
        "labels": ["Organic Carbon (OC)", "Organic Carbon", "OC"],
        "unit": "%"
    },
    "nitrogen": {
        "labels": ["Available Nitrogen (N)", "Available Nitrogen"],
        "unit": "kg/ha"
    },
    "phosphorus": {
        "labels": ["Available Phosphorus (P2O5)", "Available Phosphorus"],
        "unit": "kg/ha"
    },
    "potassium": {
        "labels": ["Available Potassium (K2O)", "Available Potassium"],
        "unit": "kg/ha"
    },
    "sulphur": {
        "labels": ["Available Sulphur (S)", "Available Sulphur"],
        "unit": "ppm"
    },
    "zinc": {
        "labels": ["Available Zinc (Zn)", "Available Zinc"],
        "unit": "ppm"
    },
    "boron": {
        "labels": ["Available Boron (B)", "Available Boron"],
        "unit": "ppm"
    },
    "iron": {
        "labels": ["Available Iron (Fe)", "Available Iron"],
        "unit": "ppm"
    },
    "manganese": {
        "labels": ["Available Manganese (Mn)", "Available Manganese"],
        "unit": "ppm"
    },
    "copper": {
        "labels": ["Available Copper (Cu)", "Available Copper"],
        "unit": "ppm"
    }
}


# ============================================================
# 1. READ SOIL REPORT PDF
# ============================================================

def _ocr_pdf_pages_with_vision(pdf_path):
    """
    Fallback OCR for scanned Soil Health Card PDFs with no selectable text layer.
    Renders up to 3 pages to PNG via PyMuPDF and extracts text via Gemini Vision
    (or local Ollama qwen2.5vl:3b if Gemini is unavailable).
    """
    rendered_paths = []
    try:
        with pymupdf.open(pdf_path) as document:
            for idx, page in enumerate(document):
                if idx >= 3:
                    break
                pix = page.get_pixmap(dpi=150)
                fd, tmp_png = tempfile.mkstemp(suffix=".png")
                os.close(fd)
                pix.save(tmp_png)
                rendered_paths.append(tmp_png)

        if not rendered_paths:
            return None, None

        ocr_prompt = (
            "Transcribe all text, tables, soil parameter values, units, ratings, "
            "soil classification, and remarks visible in this Soil Health Card image. "
            "Do not invent any missing numbers."
        )

        if is_gemini_available():
            try:
                text = analyze_crop_image(ocr_prompt, rendered_paths)
                if text and text.strip():
                    return text.strip(), "PyMuPDF + Gemini Vision OCR"
            except Exception:
                pass

        # Local Ollama vision fallback
        ollama_url = os.getenv("OLLAMA_URL", "http://127.0.0.1:11434")
        encoded = []
        for path in rendered_paths:
            with open(path, "rb") as f:
                encoded.append(base64.b64encode(f.read()).decode("utf-8"))
        payload = {
            "model": "qwen2.5vl:3b",
            "prompt": ocr_prompt,
            "images": encoded,
            "stream": False,
        }
        req = urllib.request.Request(
            f"{ollama_url}/api/generate",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=180) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            text = (data.get("response") or "").strip()
            if text:
                return text, "PyMuPDF + Ollama Qwen-VL OCR"
    except Exception:
        return None, None
    finally:
        for p in rendered_paths:
            if os.path.exists(p):
                try:
                    os.remove(p)
                except OSError:
                    pass
    return None, None


def read_soil_report(pdf_path):

    path = Path(pdf_path)

    if not path.exists():
        return {
            "success": False,
            "message": "Soil report not found."
        }

    try:

        with pymupdf.open(path) as document:

            pages = []

            for number, page in enumerate(document, start=1):

                pages.append({
                    "page": number,
                    "text": page.get_text("text").strip()
                })

    except Exception as error:

        return {
            "success": False,
            "message": f"PDF reading failed: {error}"
        }

    full_text = "\n".join(
        page["text"] for page in pages
    )

    if not full_text.strip():
        ocr_text, ocr_method = _ocr_pdf_pages_with_vision(str(path))
        if ocr_text:
            return {
                "success": True,
                "total_pages": len(pages),
                "extracted_text": ocr_text,
                "pages": pages,
                "ocr_required": True,
                "extraction_method": ocr_method,
            }

        return {
            "success": False,
            "message": "No readable text found in PDF and OCR could not extract text.",
            "ocr_required": True
        }

    return {
        "success": True,
        "total_pages": len(pages),
        "extracted_text": full_text,
        "pages": pages,
        "ocr_required": False,
        "extraction_method": "PyMuPDF",
    }


# ============================================================
# 2. EXTRACT NUMERICAL SOIL PARAMETERS
# ============================================================

def extract_soil_parameters(text):

    normalized = re.sub(r"\s+", " ", text)

    measurements = {}

    for key, details in SOIL_PARAMETERS.items():

        value = None
        matched_label = None

        for label in details["labels"]:

            pattern = (
                re.escape(label)
                + r"\s*[:\-]?\s*"
                + r"([0-9]+(?:\.[0-9]+)?)"
            )

            match = re.search(
                pattern,
                normalized,
                re.IGNORECASE
            )

            if match:
                value = float(match.group(1))
                matched_label = label
                break

        measurements[key] = {
            "parameter": details["labels"][0],
            "value": value,
            "unit": details["unit"],
            "status": "extracted" if value is not None else "not_found",
            "matched_label": matched_label
        }

    return measurements


# ============================================================
# 3. EXTRACT LABORATORY RATINGS
# ============================================================

def extract_laboratory_ratings(text):

    normalized = re.sub(r"\s+", " ", text)

    rating_pattern = re.compile(
        r"\b("
        r"slightly\s+alkaline|"
        r"slightly\s+acidic|"
        r"normal|"
        r"non[- ]saline|"
        r"saline|"
        r"low|"
        r"medium|"
        r"high|"
        r"sufficient|"
        r"deficient|"
        r"very\s+low|"
        r"very\s+high"
        r")\b",
        re.IGNORECASE
    )

    ratings = {}

    for key, details in SOIL_PARAMETERS.items():

        rating = None

        for label in details["labels"]:

            pattern = (
                re.escape(label)
                + r"\s*[:\-]?\s*"
                + r"[0-9]+(?:\.[0-9]+)?"
                + r"(?:\s*(?:dS/m|kg/ha|ppm|%))?"
                + r"\s*[-–—:]?\s*"
                + r"(" + rating_pattern.pattern + r")"
            )

            match = re.search(
                pattern,
                normalized,
                re.IGNORECASE
            )

            if match:
                rating = match.group(1)
                break

        ratings[key] = rating

    return ratings


# ============================================================
# 4. EXTRACT LABORATORY RECOMMENDATIONS
# ============================================================

def extract_laboratory_recommendations(text):

    headings = [
        "Organic Matter Enrichment",
        "pH & Alkalinity Buffering",
        "Micronutrient Correction",
        "Macronutrient Fertilizer Adjustment"
    ]

    normalized = re.sub(r"\s+", " ", text)

    recommendations = {}

    heading_positions = []

    for heading in headings:

        position = normalized.lower().find(heading.lower())

        if position != -1:
            heading_positions.append((position, heading))

    heading_positions.sort()

    for index, (start, heading) in enumerate(heading_positions):

        content_start = start + len(heading)

        if index + 1 < len(heading_positions):
            content_end = heading_positions[index + 1][0]
        else:
            note_position = normalized.lower().find(
                "note:", content_start
            )

            content_end = (
                note_position if note_position != -1
                else len(normalized)
            )

        recommendations[heading] = normalized[
            content_start:content_end
        ].strip()

    for heading in headings:
        recommendations.setdefault(heading, None)

    return recommendations


# ============================================================
# 5. IDENTIFY SOIL SAMPLE INFORMATION
# ============================================================

def extract_sample_information(text):

    sample_match = re.search(
        r"SHC\s*No\s*:\s*([A-Z0-9\-/]+)",
        text,
        re.IGNORECASE
    )

    simulated = bool(re.search(
        r"SIMULATED TEST SAMPLE|"
        r"Simulated test report|"
        r"Simulated Test Data",
        text,
        re.IGNORECASE
    ))

    soil_class_match = re.search(
        r"(?:Soil Classification|Soil Type|Soil Texture)\s*[:\-\n]\s*([A-Za-z][A-Za-z\s,/&-]{2,50})",
        text,
        re.IGNORECASE,
    )
    soil_classification = (
        soil_class_match.group(1).strip().splitlines()[0].strip()
        if soil_class_match
        else None
    )

    return {
        "sample_id": sample_match.group(1) if sample_match else None,
        "is_simulated": simulated,
        "soil_classification": soil_classification,
    }


# ============================================================
# 6. COMPLETE SOIL REPORT ANALYSIS
# ============================================================

def analyze_soil_report(pdf_path):

    report = read_soil_report(pdf_path)

    if not report["success"]:
        return report

    text = report["extracted_text"]

    sample_info = extract_sample_information(text)

    measurements = extract_soil_parameters(text)
    missing_parameters = [
        item["parameter"]
        for item in measurements.values()
        if item.get("status") != "extracted"
    ]

    return {
        "success": True,

        "sample_id": sample_info["sample_id"],

        "soil_classification": sample_info["soil_classification"],

        "is_simulated": sample_info["is_simulated"],

        "data_status": (
            "simulated_test_data"
            if sample_info["is_simulated"]
            else "extracted_unverified"
        ),

        "total_pages": report["total_pages"],

        "soil_measurements": measurements,

        "missing_parameters": missing_parameters,

        "laboratory_ratings": extract_laboratory_ratings(text),

        "laboratory_recommendations": (
            extract_laboratory_recommendations(text)
        ),

        "extraction_method": report.get("extraction_method", "PyMuPDF"),

        "ocr_required": report.get("ocr_required", False),

        "message": (
            "Soil report text extracted successfully. "
            "Verify extracted values against the original report."
        )
    }


# ============================================================
# 7. SIMPLE SOIL ANALYSIS TEST
# ============================================================

if __name__ == "__main__":

    print("AGRIWISE SOIL REPORT PROCESSOR")
    print("=" * 45)

    print("PDF extraction functions loaded successfully.")

    print("Supported parameters:")

    for key, details in SOIL_PARAMETERS.items():
        print("-", key, ":", details["unit"])
