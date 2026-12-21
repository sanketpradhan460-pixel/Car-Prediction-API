# Car Price Prediction API

An end-to-end Machine Learning REST API that predicts the estimated selling price of a used car based on its specifications using a trained Random Forest Regression model.

Built with **FastAPI, scikit-learn, Joblib, Redis, Docker, Prometheus, Grafana**, and configured for **Render** deployment.

## Project Structure

```text
.
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes_auth.py
│   │   └── routes_predict.py
│   ├── cache/
│   │   └── redis_cache.py
│   ├── core/
│   │   ├── config.py
│   │   ├── dependencies.py
│   │   ├── exceptions.py
│   │   └── security.py
│   ├── middleware/
│   │   └── logging_middleware.py
│   ├── models/
│   │   └── model.joblib
│   └── services/
│       └── model_service.py
├── DataSet/
│   └── car-details.csv
├── training/
│   ├── __init__.py
│   ├── train_model.py
│   └── train_utils.py
├── .dockerignore
├── .env.example
├── .gitignore
├── docker-compose.yml
├── Dockerfile
├── prometheus.yml
├── render.yaml
├── requirements.txt
└── README.md
```

## API Endpoints & Localhost Links

When running locally with Uvicorn or Docker Compose on port `8000`:

- **API Root:** http://localhost:8000/
- **Health Check:** http://localhost:8000/health
- **Swagger UI (Interactive Docs):** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc
- **Prometheus Metrics:** http://localhost:8000/metrics
- **Login Endpoint:** `POST http://localhost:8000/login`
- **Predict Endpoint:** `POST http://localhost:8000/predict`

When running the full Docker Compose stack:

- **Prometheus UI:** http://localhost:9090
- **Grafana UI:** http://localhost:3000

### 1. Login (`POST /login`)

```json
{
  "username": "sanket",
  "password": "<AUTH_PASSWORD>"
}
```

Response:

```json
{
  "access_token": "<JWT_TOKEN>",
  "token_type": "bearer"
}
```

### 2. Predict (`POST /predict`)

Required headers:
- `api-key`: value of `API_KEY` (default local `.env`: `demo-key`)
- `token`: `<JWT_TOKEN>` returned from `/login`

Request body:

```json
{
  "company": "Maruti",
  "year": 2018,
  "owner": "First",
  "fuel": "Petrol",
  "seller_type": "Individual",
  "transmission": "Manual",
  "km_driven": 45000,
  "mileage_mpg": 48.0,
  "engine_cc": 1197.0,
  "max_power_bhp": 81.8,
  "torque_nm": 113.0,
  "seats": 5.0
}
```

Response:

```json
{
  "predicted_price": "512,345.67"
}
```

## Local Setup

1. Create and activate a virtual environment:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and configure your values:

   ```env
   API_KEY=demo-key
   JWT_SECRET_KEY=secret
   AUTH_USERNAME=sanket
   AUTH_PASSWORD=change-this-password
   REDIS_URL=redis://localhost:6379
   MODEL_PATH=app/models/model.joblib
   ```

   Redis is optional: if Redis is not running or `REDIS_URL` is empty, the API automatically bypasses the cache and returns live model predictions.

4. Run the API:

   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

## Docker Setup

Build and run the API container:

```bash
docker build -t car-price-api .
docker run -p 8000:8000 --env-file .env car-price-api
```

Run the full stack (FastAPI, Redis, Prometheus, Grafana):

```bash
docker compose up --build
```

Stop the stack:

```bash
docker compose down
```

## Retrain the Model

```bash
python -m training.train_model
```

## Deploy on Render

This repository includes a valid `render.yaml` Blueprint and production `Dockerfile` (respecting Render's dynamic `$PORT` environment variable and `/health` check).

1. Commit and push these changes to the `main` branch on GitHub.
2. In Render, click **New +** -> **Blueprint** and connect your repository.
3. Render automatically reads `render.yaml`, builds the Docker image, generates `API_KEY` and `JWT_SECRET_KEY`, and checks `/health`.
4. Optional environment variables you can configure in the Render Dashboard:
   - `AUTH_USERNAME` / `AUTH_PASSWORD` (defaults to `sanket` / `2006` if unset — change these in production!)
   - `REDIS_URL` (attach a Render Key Value / Upstash Redis URL to enable caching)
