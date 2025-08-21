# Ride Quality Routing Prototype

A full-stack prototype that fetches 3 alternative routes from OpenRouteService (ORS), samples points along each, matches nearest road-quality records from a local DB, computes average score, and classifies routes as good/average/poor.

## Structure
- backend/ — FastAPI + SQLAlchemy service
- frontend/ — Leaflet-based UI
- data/mock_quality.csv — mock seed data

## Requirements
- Python 3.10+
- ORS API Key (free at https://openrouteservice.org/)

## Backend setup
1. Create a virtual environment and install dependencies:
   - Windows (PowerShell):
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     pip install -r backend/requirements.txt
     ```
2. Set environment variables:
   - ORS API key (required):
     ```powershell
     $env:ORS_API_KEY = "YOUR_ORS_KEY"
     ```
   - Optional DB URL:
     ```powershell
     # SQLite default is already set; example Postgres URL:
     $env:DATABASE_URL = "postgresql+psycopg2://user:pass@localhost:5432/ride_quality"
     ```
3. Seed the database:
   ```powershell
   python backend/seed_db.py
   ```
4. Run the API:
   ```powershell
   python -m uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000
   ```
5. Test health:
   - http://localhost:8000/health

## Frontend
Open `frontend/index.html` in a browser. Enter start/end lat/lon and click "Get Routes". The 3 routes will render as:
- green = good
- orange = average
- red = poor

Make sure the backend is running at http://localhost:8000 and CORS is allowed (it is by default).

## API
- GET /health → `{ "status": "ok" }`
- POST /routes
  - Request body:
    ```json
    {
      "start": { "lat": 11.0168, "lon": 76.9558 },
      "end":   { "lat": 11.1085, "lon": 77.3476 }
    }
    ```
  - Response body:
    ```json
    {
      "routes": [
        {
          "geometry": [[76.9558, 11.0168], [..]],
          "summary": { "average_score": 6.5, "classification": "average" }
        },
        { ... },
        { ... }
      ]
    }
    ```

## Notes
- This prototype uses a simple brute-force nearest neighbor search over road_quality for clarity; spatial indexing can be added for scale.
- Sampling density is configurable via `MAX_SAMPLES_PER_ROUTE` env var (default 50).
- For Postgres: create the DB and set `DATABASE_URL`, then start the backend; SQLAlchemy will create the schema.