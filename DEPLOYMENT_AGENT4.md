# AgriWise Agent 4 and deployment

## What changed
- Agent 4 now calls the official data.gov.in AGMARKNET resource from the backend.
- It paginates Karnataka results and normalizes the source fields.
- Successful API results are upserted into MySQL when MySQL is configured.
- If the API is unavailable, it reads existing SQL records, then the supplied Karnataka CSV cache.
- The frontend Market Intelligence page now calls the backend; hard-coded sample prices and illustrative price changes have been removed.
- Added market endpoints: `GET /market/health`, `GET /market/summary`, `POST /market/agent`.
- Added MySQL schema and environment examples. Existing Agent 1/2/3 files were retained.

## Data integrity note
The supplied fallback `karnataka_cleaned_prices.csv` contains 498 observations, 95 distinct commodities, 27 districts and one arrival date (2026-12-01). It does **not** contain five days of observations for 150 crops or all 30 districts. The other CSV is a broader all-India extract with one arrival date. This project intentionally does not manufacture prices, dates, or district coverage. The API may expand coverage when a valid key and live resource access are available. Historical fallback records are returned with their actual source dates.

The official dataset is “Current Daily Price of Various Commodities from Various Markets (Mandi)” from AGMARKNET, Ministry of Agriculture and Farmers Welfare. Resource ID: `9ef84268-d588-465a-a308-a864a43d0070`. It provides daily min/max/modal wholesale prices. Availability and publication dates depend on source reporting.

## Local setup
1. Install Python dependencies from `ai-services/requirements.txt`.
2. Copy `ai-services/.env.example` to `ai-services/.env`.
3. Put your own `DATA_GOV_API_KEY`, MySQL credentials and Gemini key in that local `.env`. Never commit `.env`.
4. Create MySQL database/table by running `database/market_prices_schema.sql` in MySQL Workbench.
5. Run backend:
   `cd ai-services`
   `uvicorn main:app --reload --host 0.0.0.0 --port 8000`
6. In `backend/frontend`, copy `.env.example` to `.env.local`, then run `npm install` and `npm run dev`.
7. Test `http://localhost:8000/market/health` and the Market Intelligence page.

## Verify the official API
Run from `ai-services` after setting `.env`:
`python -c "from market_agent import fetch_karnataka_prices; r=fetch_karnataka_prices(100); print('API unavailable' if r is None else f'{len(r)} valid Karnataka rows')"`
Never share the key or paste it into frontend code. If it returns `None`, check that the key is active and that the data.gov.in resource API is enabled for your account. The public resource page may list the dataset even if API access for the resource is not currently enabled.

## Deploy
### Backend (Render)
- Create a Render Web Service from the GitHub repository.
- Root directory: `ai-services`
- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
- Add backend environment variables: `DATA_GOV_API_KEY`, `MYSQL_HOST`, `MYSQL_PORT`, `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_DATABASE`, `GEMINI_API_KEY`, `CORS_ALLOW_ORIGINS`.
- Use a hosted MySQL-compatible database; local `localhost` MySQL is not reachable by Render.
- Set `CORS_ALLOW_ORIGINS` to the exact Vercel frontend origin.

### Frontend (Vercel)
- Import the same GitHub repository.
- Root directory: `backend/frontend`
- Framework: Vite
- Build command: `npm run build`
- Output directory: `dist`
- Environment variable: `VITE_API_BASE_URL=https://YOUR-RENDER-BACKEND.onrender.com`
- Redeploy after setting the environment variable.

### Important
The API key and database credentials belong only in backend hosting environment variables. Do not put them in `VITE_*` variables. Agent 1/2/3 may still depend on local Ollama or local file storage; those need separate deployment-compatible services/storage before claiming the entire platform is production-ready.
