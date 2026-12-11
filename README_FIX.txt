AGRIWISE PATCH — REPLACE THESE FILES

This patch contains complete replacement files, preserving your existing project structure.

1. Close the frontend and FastAPI terminals (Ctrl+C).
2. Extract this ZIP into your existing AgriWise project ROOT folder and choose Replace files:
   - ai-services/main.py
   - ai-services/gemini_service.py
   - ai-services/crop_disease_agent.py
   - ai-services/requirements.txt
   - backend/frontend/src/App.jsx
3. Do NOT replace/delete your other files, crop database, CSS, .env, or uploads.

BACKEND
Open PowerShell:
  cd C:\Users\harsh\AgriWise\ai-services
  ..\.venv\Scripts\Activate.ps1
  pip install -r requirements.txt
  python -m uvicorn main:app --reload

FRONTEND (new terminal):
  cd C:\Users\harsh\AgriWise\backend\frontend
  npm install
  npm run dev

Open:
  http://localhost:5173
API docs:
  http://127.0.0.1:8000/docs

IMPORTANT CONFIGURATION
- Keep your own ai-services/.env locally. This patch intentionally does NOT contain it.
- Agent 3 requires GEMINI_API_KEY in ai-services/.env.
- Agent 4 requires MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, MYSQL_DATABASE and an existing market_prices table.
- The uploaded project ZIP included an .env file. Treat credentials in that file as exposed: rotate the Gemini/data API keys and database password, then update your local .env. Never upload .env again.
- Agent 1 + Agent 2 may take several minutes because the soil report is processed by local AI models. Keep Ollama running and ensure the required models are installed.
- Agent 3 sends all selected crop photos to Gemini in one request. Agent 4 reads the local MySQL dataset; it does not claim prices are live.
- Crop recommendations are decision support only. No zero-loss or profit guarantee is made.

TEST ORDER
1. Open http://127.0.0.1:8000/health and confirm {"status":"healthy"}.
2. In the frontend click API: Not checked to verify connection.
3. Test Crop planner with a PDF and select 2 or 3 crop categories.
4. Test Crop doctor with 1–3 crop photos and a valid Gemini key.
5. Test Market intelligence after confirming MySQL credentials and market_prices table.

The frontend prints structured API responses as formatted JSON. This intentionally prevents the earlier React error where an object such as {low, high, currency} was rendered directly as a React child.
