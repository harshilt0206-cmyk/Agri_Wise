# 🌱 AgriWise – AI-Powered Smart Agriculture Platform

**AgriWise** is an AI-powered agricultural assistance platform designed initially for Karnataka, India. It helps farmers make informed farming decisions using crop recommendations, soil and land analysis, crop disease identification, weather forecasts, and agricultural market intelligence.

The platform combines specialized AI agents, agricultural datasets, external APIs, and a farmer-friendly web interface to provide practical, data-supported recommendations.

---

## 📌 Table of Contents

1. Project Overview
2. Problem Statement
3. Objectives
4. System Architecture
5. Technology Stack
6. AI Agents and Their Responsibilities
7. Crop Recommendation System
8. Crop Disease Doctor
9. Market Intelligence
10. Weather and Location Services
11. Database Design
12. Project Folder Structure
13. Application Workflow
14. API Integration
15. Installation and Setup
16. Environment Variables
17. Security and Data Reliability
18. Future Enhancements

---

## 1. Project Overview

AgriWise is designed to assist farmers throughout important stages of agricultural decision-making.

A farmer can provide:
- District and taluk.
- Land area and land shape.
- Budget and water availability.
- Preferred crop categories.
- Soil Health Card PDF.
- Land and crop photographs.

The platform processes these inputs and provides:
- Five alternative crop combination plans.
- Soil and land analysis.
- Probable crop disease identification.
- Natural and verified chemical treatment guidance.
- Weather forecasts and agricultural advisories.
- Market price analysis and selling strategies.
- Relevant agricultural government schemes.

**Initial target region:** Karnataka, India.

---

## 2. Problem Statement

Farmers often face difficulties in selecting suitable crops, understanding soil reports, identifying crop diseases, accessing reliable market information, and deciding when and where to sell their produce.

Information is frequently scattered across different sources and services.

AgriWise aims to bring these agricultural assistance capabilities together through an integrated AI-powered platform.

---

## 3. Objectives

- Recommend suitable crops based on farmer preferences and agricultural conditions.
- Generate diversified crop combinations rather than suggesting only one crop.
- Interpret soil reports and analyse visible land characteristics.
- Help identify probable crop diseases using photographs and symptoms.
- Provide natural and verified chemical disease-management guidance.
- Analyse agricultural market information and historical prices.
- Provide location-specific weather information.
- Make agricultural information easier to understand and access.

---

## 4. System Architecture

AgriWise follows a frontend–backend architecture with specialized AI and agricultural services.

```text
                 FARMER
                    |
                    v
          REACT WEB APPLICATION
             React 19 + Vite 8
                    |
                    | REST API / HTTP
                    v
             FASTAPI BACKEND
               Python + Uvicorn
                    |
          +---------+---------+
          |         |         |
          v         v         v
       AGENT 1   AGENT 2   AGENT 3
       Crop      Soil &    Crop Disease
       Planner   Land      Doctor
          |         |         |
          +---------+---------+
                    |
                    v
             AGENT 4
         Market Intelligence
                    |
          +---------+---------+
          |         |         |
          v         v         v
        GEMINI    OLLAMA     MYSQL
        FLASH     QWEN       DATABASE
          |
          v
   EXTERNAL DATA SERVICES
   Open-Meteo / data.gov.in
                    |
                    v
          RESULTS TO FARMER
```

### Architecture explanation

**Frontend:** React provides the farmer-facing interface, forms, dashboard, charts, and result displays.

**Backend:** FastAPI receives requests, validates inputs, manages uploaded files, invokes the relevant services, and returns results.

**AI layer:** Gemini Flash is the primary cloud AI model for supported text and image analysis. Ollama provides local model execution and fallback capabilities.

**Database:** MySQL stores market observations.

**External services:** Weather and agricultural market information are obtained from external APIs when available.

---

## 5. Technology Stack

| Layer | Technology | Purpose |
|---|---|---|
| Frontend | React 19 | User interface |
| Development server | Vite 8 | Frontend development and build |
| Styling | CSS | Responsive interface |
| Charts | Recharts 3 | Weather and market charts |
| Icons | Lucide React | UI icons |
| Backend | Python | Agricultural and AI logic |
| API framework | FastAPI | REST API endpoints |
| Server | Uvicorn | Runs FastAPI |
| Validation | Pydantic | Request validation |
| Primary AI | Gemini Flash (`gemini-3.5-flash-lite`) | Text and vision analysis |
| Local AI | Ollama | Local model execution |
| Text model | `qwen2.5:3b` | Local text inference |
| Vision model | `qwen2.5vl:3b` | Local image inference |
| PDF processing | PyMuPDF | Soil report extraction |
| Image processing | Pillow | Image handling and compression |
| Database | MySQL | Market observations |
| Weather API | Open-Meteo | Weather and forecasts |
| Market API | data.gov.in AGMARKNET | Agricultural market observations |

---

## 6. AI Agents and Their Responsibilities

### Agent 1 – Smart Crop Planner

**Purpose:** Generate diversified crop plans based on farmer requirements and agricultural conditions.

**Inputs:**
- District and taluk.
- Land area and shape.
- Budget.
- Water availability.
- Two or three preferred crop categories.
- Optional soil report PDF.
- Optional land photographs.

**Processing:**
1. Identifies the relevant Karnataka agro-climatic zone.
2. Receives soil and land information from Agent 2.
3. Uses the crop database and suitability scoring engine.
4. Evaluates crop compatibility, water requirements, duration, and budget.
5. Generates five alternative crop combination plans.

**Expected outputs:**
- Five alternative farming plans.
- Two to four crops per plan, where supported by the data.
- Land allocation.
- Crop duration.
- Water requirements.
- Estimated cost where verified data is available.
- Reasons and relevant agricultural information.

The crop recommendation engine uses a database of 164 crops across 11 categories, according to the current project documentation.

The system provides risk-aware decision support. It does not guarantee zero losses or guaranteed profits.

### Agent 2 – Soil and Land Intelligence

**Purpose:** Understand soil reports and visible land characteristics.

**Inputs:**
- Soil Health Card PDF.
- Up to three land photographs.

**Technologies:**
- PyMuPDF for PDF text extraction.
- Gemini Vision for supported image analysis.
- Ollama vision fallback.

**Soil parameters include:**
- pH.
- Electrical Conductivity.
- Organic Carbon.
- Nitrogen.
- Phosphorus.
- Potassium.
- Sulphur.
- Zinc, Boron, Iron, Manganese, and Copper.

**Outputs:**
- Extracted soil parameters.
- Soil observations.
- Visible land characteristics.
- Missing soil information.
- Structured information for the Crop Planner.

Photographs are used for visible surface observations; laboratory soil measurements must come from a soil report or test.

### Agent 3 – Crop Disease Doctor

**Purpose:** Identify probable crop diseases and provide management recommendations.

**Inputs:**
- Crop name.
- One to three crop or leaf photographs.
- Symptoms.
- Crop age.
- Growth stage.
- Affected area.
- Disease spread information.

**Processing:**
1. Analyses uploaded crop photographs.
2. Identifies probable disease symptoms.
3. Uses the disease knowledge base for cross-checking.
4. Retrieves relevant natural management information.
5. Checks verified chemical treatment information.
6. Provides weather-related spraying guidance when supported.

**Outputs:**
- Probable disease.
- Simple two-to-three-line explanation.
- Natural treatment options.
- Verified chemical treatment options, where available.
- Label-based dosage and precautions, where verified.

The system must not invent pesticide dosage or present uncertain image-based diagnoses as confirmed facts.

### Agent 4 – Market Intelligence

**Purpose:** Help farmers understand agricultural market conditions and make informed selling decisions.

**Data sources:**

1. Live market API: data.gov.in AGMARKNET, when accessible.
2. Historical data: MySQL and verified CSV records.
3. Simulated data: only for explicitly enabled demonstration/testing, clearly labelled as simulated.

**Analysis:**
- Commodity-wise market observations.
- District-wise market comparison.
- Available modal prices.
- Historical price trends where sufficient observations exist.
- Market price variation.
- Potential oversupply indicators when supported by data.
- Selling and marketing strategies.

**Marketing strategies may include:**
- Comparing nearby APMC markets.
- Farmer Producer Organisations (FPOs).
- e-NAM opportunities.
- Grading and quality improvement.
- Transport-cost comparison.
- Timing and planning of sales.

The agent also provides relevant government scheme information with official source links where available.

---

## 7. Crop Recommendation System

The crop recommendation system uses the agricultural crop dataset and suitability profiles.

The documented dataset includes 164 crops across 11 categories.

Crop evaluation considers available information such as:
- Soil type and pH.
- District and agro-climatic zone.
- Rainfall and temperature.
- Water availability.
- Crop duration.
- Farmer preferences.
- Budget and land allocation.

The planner generates five alternative plans rather than presenting one crop as the only solution.

The quality of recommendations depends on the completeness and reliability of the agricultural profiles.

---

## 8. Crop Disease Knowledge Base

The Crop Disease Doctor uses a structured disease knowledge base.

It includes:
- Crop and disease associations.
- Symptom groups.
- Natural management information.
- Verified treatment records.
- Pesticide information where supported by reliable references.

Chemical treatment details should be shown only when the relevant crop, disease, product label, application guidance, and safety information are verified.

---

## 9. Market Intelligence Data Strategy

AgriWise uses a three-level data hierarchy.

| Category | Source | Usage |
|---|---|---|
| A – Live API | data.gov.in AGMARKNET | Live market observations when available |
| B – Historical | MySQL and verified CSV | Historical analysis |
| C – Simulated | Demo dataset | Testing only, clearly labelled |

The documented Karnataka CSV snapshot contains 498 observations, 95 commodities, and 27 districts, dated 1 December 2026.

Historical trends must not be claimed when there is insufficient date coverage.

---

## 10. Weather and Location Services

### Weather

Open-Meteo provides:
- Current weather information.
- Hourly weather forecasts.
- Seven-day forecasts.
- Rain probability and other available weather parameters.

### Location

Farmers can select their Karnataka district and taluk or use GPS location where permission is granted.

The location service maps district and taluk information to Karnataka's ten agro-climatic zones.

Weather information can support agricultural advisories, including conditions relevant to spraying.

---

## 11. Database Design

The documented MySQL database is:

`agriwise_db`

The market table is:

`market_prices`

The database stores market observations and uses a SHA-256 `record_hash` for duplicate detection.

The database schema is maintained in:

`database/market_prices_schema.sql`

---

## 12. Project Folder Structure

```text
AgriWise/
│
├── .venv/
│
├── database/
│   └── market_prices_schema.sql
│
├── ai-services/
│   ├── main.py
│   ├── gemini_service.py
│   ├── ollama_service.py
│   ├── weather_and_schemes.py
│   ├── location_service.py
│   ├── agro_climatic_zones.py
│   ├── taluk_mapping.py
│   ├── soil_service.py
│   ├── land_soil_agent.py
│   ├── crop_data.py
│   ├── crop_profiles.py
│   ├── crop_recommendation.py
│   ├── crop_planner_agent.py
│   ├── crop_disease_database.py
│   ├── crop_disease_agent.py
│   ├── market_agent.py
│   └── CSV datasets
│
└── backend/
    └── frontend/
        ├── index.html
        ├── package.json
        └── src/
            ├── App.jsx
            └── App.css
```

---

## 13. Application Workflow

### Farmer request workflow

1. Farmer opens the AgriWise dashboard.
2. Selects a district and taluk or uses GPS.
3. Provides farming preferences and land details.
4. Uploads optional soil reports and photographs.
5. Frontend sends information to FastAPI.
6. Backend validates the inputs.
7. Relevant AI agents and agricultural services process the request.
8. Backend returns structured results.
9. React displays recommendations and analysis.

### Important API flows

| API endpoint | Purpose |
|---|---|
| `GET /health` | Backend health check |
| `GET /api/meta/locations` | Location and crop metadata |
| `GET /api/weather` | Weather information |
| `GET /market/summary` | Market summary |
| `POST /api/crop-planner` | Crop planning pipeline |
| `POST /api/crop-doctor` | Crop disease analysis |
| `POST /market/agent` | Market intelligence |

Refer to the running FastAPI Swagger documentation for the exact current request schemas and available endpoints.

---

## 14. API Integration

### Open-Meteo

Used for weather and forecast information. No API key is required for the documented public API usage.

### data.gov.in

Used for AGMARKNET market information when the API is accessible.

A valid data.gov.in API key may be configured through the backend environment file.

### Google Gemini

Used for supported text and image analysis tasks.

### Ollama

Provides local AI model execution and fallback functionality.

---

## 15. Installation and Setup

### Prerequisites

Install the following:
- Python.
- Node.js and npm.
- MySQL.
- Ollama, if local model fallback is required.
- Git.

### Step 1 – Clone the repository

```bash
git clone https://github.com/harshilt0206-cmyk/Agri_Wise.git
cd Agri_Wise
```

### Step 2 – Configure the Python environment

The project documentation uses a root-level `.venv` environment.

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install backend dependencies:

```powershell
pip install -r ai-services\requirements.txt
```

### Step 3 – Configure environment variables

Create:

`ai-services/.env`

Use `ai-services/.env.example` as the template, if present.

Add your own API credentials and MySQL configuration. Never upload this file to GitHub.

### Step 4 – Configure MySQL

1. Start the MySQL server.
2. Create the required database.
3. Apply the schema in `database/market_prices_schema.sql`.
4. Configure the database credentials in `ai-services/.env`.

### Step 5 – Configure Ollama (optional local fallback)

Install Ollama and obtain the required models:

```bash
ollama pull qwen2.5:3b
ollama pull qwen2.5vl:3b
```

Start Ollama when local model fallback is required.

### Step 6 – Start the FastAPI backend

Open the first terminal from the project root:

```powershell
cd ai-services
..\ .venv\Scripts\python.exe -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

If copying the command, remove the space between `..\` and `.venv` so the command reads:

```powershell
..\.venv\Scripts\python.exe -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Backend:

`http://127.0.0.1:8000`

API documentation:

`http://127.0.0.1:8000/docs`

### Step 7 – Start the React frontend

Open a second terminal from the project root:

```powershell
cd backend\frontend
npm install
npm run dev
```

Frontend:

`http://localhost:5173`

Keep both terminals running while using the application.

---

## 16. Environment Variables

The backend uses environment variables for private configuration.

| Variable | Purpose |
|---|---|
| `GEMINI_API_KEY` | Google Gemini access |
| `DATA_GOV_API_KEY` | data.gov.in access |
| `MYSQL_HOST` | MySQL host |
| `MYSQL_PORT` | MySQL port |
| `MYSQL_USER` | MySQL username |
| `MYSQL_PASSWORD` | MySQL password |
| `MYSQL_DATABASE` | Database name |
| `CORS_ALLOW_ORIGINS` | Allowed frontend origins |

Use your own credentials. Do not commit real secrets.

---

## 17. Security and Data Reliability

AgriWise follows important data reliability principles:

- API keys remain in backend environment variables.
- Private farmer uploads must not be committed to GitHub.
- Soil chemistry must come from actual soil reports or laboratory tests.
- Land photographs are used for visual observations, not chemical soil measurements.
- Pesticide dosage must come from verified product-label information.
- Live, historical, and simulated market data must be distinguished.
- Crop recommendations are decision support, not guarantees of profit.
- Missing data must be reported rather than fabricated.

---

## 18. Future Enhancements

Potential future improvements include:

- Expanded verified Karnataka agricultural knowledge bases.
- Additional official agricultural data integrations.
- More detailed district and taluk coverage.
- Improved market-price history and forecasting.
- Additional Indian language support.
- Farmer feedback and recommendation evaluation.
- Mobile-friendly farmer application.
- Production deployment and monitoring.

---

## 👨‍💻 Project Information

**Project:** AgriWise – AI-Powered Smart Agriculture Platform

**Initial Region:** Karnataka, India

**Domain:** Artificial Intelligence, Agentic AI, Agriculture, Machine Learning, Data Analytics

**Repository:** https://github.com/harshilt0206-cmyk/Agri_Wise

---

*AgriWise aims to make agricultural decision-making more accessible through AI, reliable agricultural information, and integrated digital services.*