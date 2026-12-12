
# 🌱 AgriWise — AI-Powered Smart Agriculture Platform

AgriWise is an AI-powered agricultural assistance platform designed to help farmers make informed farming decisions using soil analysis, crop recommendations, disease detection, market intelligence, weather information, and government scheme awareness.

**Initial focus:** Karnataka, India.

---

## 🚀 Key Features

- Smart crop planning with diversified crop combinations.
- Soil Health Card PDF analysis.
- Land photo analysis.
- Crop disease identification using leaf images.
- Natural treatment and verified pesticide guidance.
- Agricultural market price and trend analysis.
- Weather forecasts and agricultural advisories.
- Government agricultural scheme information.
- Karnataka district, taluk, and agro-climatic zone support.

## 🤖 AI Agents and Responsibilities

### Agent 1 — Smart Crop Planner
- Accepts farmer preferences, land size, budget, water availability, and location.
- Uses crop suitability information and soil analysis.
- Generates five alternative crop plans.
- Suggests combinations of crops with different durations.
- Provides land allocation, reasoning, risks, and harvest information.

### Agent 2 — Soil and Land Intelligence
- Processes Soil Health Card PDFs.
- Extracts soil parameters such as pH, EC, organic carbon, N, P, and K.
- Analyses uploaded land photographs for visible surface characteristics.
- Supplies structured soil and land information to the crop planner.

### Agent 3 — Crop Disease Doctor
- Accepts up to three crop or leaf photographs.
- Analyses possible crop diseases and symptoms.
- Provides natural management suggestions.
- Uses verified treatment and pesticide information.
- Avoids inventing pesticide dosages or unsupported recommendations.

### Agent 4 — Market Intelligence
- Retrieves agricultural market observations.
- Analyses historical prices and market arrivals.
- Identifies possible price trends and oversupply risks.
- Suggests marketing strategies.
- Provides relevant government scheme information.

## 🏗️ System Architecture

```text
                  FARMER
                    |
                    v
          REACT FRONTEND (Vite)
                    |
              REST API / HTTP
                    |
                    v
          FASTAPI BACKEND (Python)
                    |
          +---------+---------+
          |                   |
          v                   v
     AI SERVICES         EXTERNAL APIs
          |                   |
   +------+------+       +----+------+
   |      |      |       |           |
   v      v      v       v           v
 Agent 1 Agent 2 Agent 3 Weather   AGMARKNET
 Crop    Soil &  Disease Open-Meteo data.gov.in
 Planner Land    Doctor
          |
          v
       Agent 4
 Market Intelligence
          |
          v
       MySQL DB
```

The FastAPI backend coordinates the AI agents, processes farmer inputs, and communicates with external services and the database.

## 🛠️ Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React 19, Vite 8, CSS |
| Charts | Recharts |
| Icons | Lucide React |
| Backend | Python, FastAPI, Uvicorn |
| Data validation | Pydantic |
| Cloud AI | Google Gemini Flash |
| Local AI | Ollama |
| Local text model | Qwen 2.5 3B |
| Local vision model | Qwen 2.5 VL 3B |
| Database | MySQL |
| PDF processing | PyMuPDF |
| Image processing | Pillow |
| Weather | Open-Meteo |
| Market data | data.gov.in AGMARKNET |

## 📂 Project Structure

```text
AgriWise/
│
├── ai-services/
│   ├── main.py
│   ├── gemini_service.py
│   ├── ollama_service.py
│   ├── crop_data.py
│   ├── crop_profiles.py
│   ├── crop_recommendation.py
│   ├── crop_planner_agent.py
│   ├── land_soil_agent.py
│   ├── soil_service.py
│   ├── crop_disease_agent.py
│   ├── crop_disease_database.py
│   ├── market_agent.py
│   ├── weather_and_schemes.py
│   ├── location_service.py
│   ├── agro_climatic_zones.py
│   └── requirements.txt
│
├── backend/
│   └── frontend/
│       ├── src/
│       │   ├── App.jsx
│       │   ├── App.css
│       │   └── assets/
│       ├── public/
│       ├── package.json
│       └── index.html
│
├── database/
│   └── market_prices_schema.sql
│
├── docs/
│
├── .gitignore
└── README.md
```

## 🔄 How AgriWise Works

1. Farmer enters location, land size, budget, crop preferences, and water availability.
2. Farmer can upload a soil report and land photographs.
3. Backend processes the information using Soil and Land Intelligence.
4. Crop Planner evaluates suitable crops and generates alternative plans.
5. Disease Doctor analyses crop images when disease assistance is requested.
6. Market Intelligence analyses available market observations and provides selling strategies.
7. Weather services provide forecasts and relevant agricultural advisories.
8. Results are displayed through the React dashboard.

## 🌦️ Data Sources

The platform is designed to use reliable agricultural information and public data sources.

- ICAR — Indian Council of Agricultural Research.
- University of Agricultural Sciences, Bengaluru and Dharwad.
- Karnataka Agriculture Department.
- IMD — India Meteorological Department.
- KVK — Krishi Vigyan Kendra.
- Open-Meteo — Weather information.
- data.gov.in — AGMARKNET agricultural market observations.

## 💻 Installation and Setup

### Prerequisites

- Python 3.10 or later (use a version supported by the project dependencies).
- Node.js and npm.
- MySQL.
- Git.
- Ollama (optional, for local AI fallback).

### 1. Clone the repository

```bash
git clone https://github.com/harshilt0206-cmyk/Agri_Wise.git
cd Agri_Wise
```

### 2. Configure backend

```bash
cd ai-services
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create your local `.env` file using `.env.example` and configure your own credentials.

### 3. Start FastAPI

```bash
python -m uvicorn main:app --reload --port 8000
```

API documentation:

http://127.0.0.1:8000/docs

### 4. Start React frontend

Open another terminal:

```bash
cd backend/frontend
npm install
npm run dev
```

Open:

http://localhost:5173

## 🔐 Environment Variables

Configure the following values in your local `ai-services/.env` file:

```env
GEMINI_API_KEY=your_gemini_api_key
DATA_GOV_API_KEY=your_data_gov_api_key

MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=your_mysql_user
MYSQL_PASSWORD=your_mysql_password
MYSQL_DATABASE=agriwise_db
```

Never upload `.env` files, passwords, API keys, or private farmer documents to GitHub.

## 🛡️ Reliability and Safety

- Crop recommendations are decision-support suggestions, not guaranteed profit or zero-loss predictions.
- Soil chemical values should come from actual soil reports or verified sources.
- Land photographs cannot establish laboratory soil chemistry.
- Pesticide guidance must be based on verified product labels.
- Market observations must be identified as live, historical, or simulated.
- Missing data should be reported rather than fabricated.
- AI fallback models help maintain service availability when cloud AI is unavailable.

## 🎯 Project Vision

AgriWise aims to make agricultural information more accessible by combining AI agents, verified agricultural knowledge, market intelligence, and weather services into one platform.

The long-term vision is to expand beyond Karnataka while maintaining reliable, region-specific agricultural recommendations.

---

## 👨‍💻 Project Information

**Project:** AgriWise — AI-Powered Smart Agriculture Platform

**Domain:** Artificial Intelligence | Agriculture | Agentic AI

**Initial Region:** Karnataka, India

**Repository:** https://github.com/harshilt0206-cmyk/Agri_Wise

---

**Disclaimer:** AgriWise is an agricultural decision-support platform. Farmers should verify critical farming, disease-treatment, pesticide, and financial decisions with qualified agricultural experts and official sources.
