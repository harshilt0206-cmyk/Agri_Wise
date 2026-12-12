# AgriWise weather integration update

## Weather
- Dashboard date and time now use the browser's current time formatted for Asia/Kolkata.
- Weather uses Open-Meteo's public forecast endpoint (no API key required for ordinary non-commercial use).
- Farmers can allow browser GPS or select a Karnataka city/district.
- The card displays current conditions, feels-like temperature, humidity, wind, current precipitation, hourly rain probability/amount, and a 7-day forecast.
- The UI shows an explicit unavailable state if location permission or the weather service fails; it does not substitute fabricated readings.

## Important scope and verification
This update intentionally limits application changes to the dashboard weather/date integration and removes a hard-coded MySQL password from the legacy market CSV importer. Existing Agent 1, Agent 2, Agent 3 and Agent 4 source modules were otherwise preserved.
The uploaded frontend currently contains demo/sample UI for crop planner, crop doctor and market intelligence; their visible buttons are not proof of end-to-end agent integration. Do not claim all four agents are production-ready until API-to-UI integration and live tests are completed.

## Market data
Existing market CSV records are preserved. Do not present sample/historical records as today's live prices. Synthetic/mock market values, if added for demonstrations, must be visibly labelled as simulated and must never be mixed with actual API records or used for real farm selling decisions.

## Run locally
Backend:
    cd ai-services
    python -m uvicorn main:app --reload

Frontend:
    cd backend/frontend
    npm install
    npm run dev

Weather is fetched from the browser and requires an internet connection. GPS normally requires localhost or HTTPS.

## Agent 4 demonstration fallback dataset
- Added `ai-services/market_demo_prices.csv`: 12,825 clearly-labelled simulated rows derived from the project's existing Karnataka market-price ranges (27 districts × 95 commodities × 5 dates).
- Every row carries `source=SIMULATED_DEMO_NOT_LIVE` and `data_status=SIMULATED_DEMO`. These are synthetic demonstration values, not APMC observations or a real five-day price history.
- Optional SQL import: configure `ai-services/.env` with `MYSQL_HOST`, `MYSQL_USER`, `MYSQL_PASSWORD`, and `MYSQL_DATABASE`, ensure the existing `market_prices` table exists, then run:
      python import_market_demo_data.py
- Do not mix these rows with actual data.gov.in records in charts or farmer advice. Always display a visible "SIMULATED DEMO DATA — NOT LIVE MARKET PRICES" label and filter by `source`.
