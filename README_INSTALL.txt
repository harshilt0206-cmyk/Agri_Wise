AGRIWISE ENHANCEMENT PATCH — WEATHER + FARMER-FRIENDLY UI

This patch is based on the uploaded full project and the latest AgriWise fixed patch.
It intentionally contains ONLY the files to replace. It does not include .env,
node_modules, uploads, crop databases, or other private configuration.

REPLACE THESE FILES in your existing project root:
1) ai-services/main.py
2) backend/frontend/src/App.jsx
3) backend/frontend/src/App.css

Before replacing:
- Stop FastAPI and Vite with Ctrl+C in their own terminals.
- Make a backup copy of the three existing files.

WHAT CHANGED
- Adds GET /api/weather?district=Mandya&taluk=Maddur using Open-Meteo geocoding and forecast.
- Adds a 5-day weather card on the Overview page.
- Shows rain chance, expected rainfall, maximum temperature and a short farm advisory.
- Weather advisory warns about rain before spraying/fertilizer and reminds farmers to check soil moisture.
- Crop planner now displays a short farmer-facing summary: top crop names, brief reasons and crop combinations.
- Crop doctor now displays the farmer_report and practical care guidance instead of raw JSON.
- Larger desktop layout, larger input fields, more spacious cards and crop photo cards.
- Market result is shown as a short farmer-facing summary.
- Existing endpoint paths and existing Agent 1–4 functions are preserved.

RUN
Backend terminal:
  cd C:\Users\harsh\AgriWise\ai-services
  ..\.venv\Scripts\Activate.ps1
  python -m uvicorn main:app --reload

Frontend terminal (separate):
  cd C:\Users\harsh\AgriWise\backend\frontend
  npm run dev

TEST
1) http://127.0.0.1:8000/health
2) http://127.0.0.1:8000/api/weather?district=Mandya&taluk=Maddur
3) http://localhost:5173

IMPORTANT
- Weather requires internet access from the FastAPI computer. No weather API key is needed.
- Weather forecasts are not guarantees; recheck before field operations.
- Manure/fertilizer advice is intentionally conservative. Apply based on soil test, crop stage and locally verified recommendations; the app must not invent doses or dates.
- Crop disease image analysis is preliminary. Confirm uncertain/serious cases with KVK/agriculture officers.
- The original uploaded project ZIP contained ai-services/.env. Rotate any credentials from that file and keep the new .env only on your computer. Do not upload it.
- This patch has not been tested against your local database, Gemini key, or Ollama installation. Existing credentials and services must be configured locally.
