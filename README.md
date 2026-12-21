# 🚗 Car Price Prediction API

An end-to-end Machine Learning API that predicts the estimated selling price of a car based on its specifications using a trained Regression model.

The project integrates **FastAPI, Docker, Redis, Joblib, Prometheus, and Grafana** to build, deploy, cache, and monitor a machine learning prediction service.

The trained model is serialized using Joblib and integrated into a REST API for real-time predictions. Redis is used for caching and data storage, while Prometheus and Grafana provide monitoring and performance visualization.

## 🌟 Project Overview

This project demonstrates how a traditional Machine Learning model can be transformed into a deployable and monitorable API service.

### Key Features

- **Machine Learning:** Car price prediction using a trained Regression model.
- **Model Serialization:** Saved and loaded the trained model using Joblib.
- **FastAPI:** RESTful API for handling prediction requests.
- **Docker:** Containerized application for consistent deployment.
- **Redis:** Used for caching prediction results and storing application data.
- **Prometheus:** Collects API performance and application metrics.
- **Grafana:** Visualizes monitoring metrics through dashboards.
- **Render:** Cloud deployment of the API.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Scikit-learn | Machine Learning |
| Regression | Car price prediction |
| Joblib | Model serialization |
| FastAPI | Backend REST API |
| Redis | Caching and data storage |
| Docker | Application containerization |
| Prometheus | Metrics collection |
| Grafana | Monitoring dashboards |
| Render | Cloud deployment |

## 🏗️ System Architecture

```text
             User / Client
                   |
                   v
             FastAPI Server
                   |
                   v
           Input Validation
                   |
                   v
             Redis Cache
              /       \
         Cache Hit   Cache Miss
             |           |
             |           v
             |      Joblib Model
             |           |
             |           v
             |     Price Prediction
             |           |
             |           v
             |      Store in Redis
             |           |
             +-----------+
                   |
                   v
            Prediction Response
                   |
                   v
             Prometheus
                   |
                   v
               Grafana
             Monitoring

       Docker Containerization
                   |
                   v
              Render Cloud
```

## 📂 Project Structure

```text
Car-Price-Prediction-API/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── model.py
│   ├── schemas.py
│   └── redis_client.py
│
├── model/
│   └── car_price_model.joblib
│
├── training/
│   └── train_model.py
│
├── monitoring/
│   └── prometheus.yml
│
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .gitignore
└── README.md
```

*Note: Update the structure above to match your actual repository.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Car-Price-Prediction-API
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Configure the Redis connection and other application settings using environment variables.

For example:

```env
REDIS_URL=redis://localhost:6379
```

Use your actual Redis connection URL and keep credentials in environment variables.

### 5. Run the FastAPI Application

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

### 6. Explore API Documentation

FastAPI automatically generates interactive API documentation.

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## 🐳 Docker Setup

The application is containerized using Docker.

Build the Docker image:

```bash
docker build -t car-price-api .
```

Run the container:

```bash
docker run -p 8000:8000 car-price-api
```

If you use Docker Compose to run FastAPI and Redis together:

```bash
docker compose up --build
```

To stop the containers:

```bash
docker compose down
```

## ⚡ Redis Caching

Redis is integrated to improve API efficiency by caching prediction results.

**How caching works:**

1. A client sends a car specification to the API.
2. The API checks Redis for an existing prediction.
3. If the result exists, it returns the cached prediction.
4. Otherwise, the ML model generates a prediction.
5. The result is stored in Redis for future requests.

This reduces unnecessary model inference for repeated requests.

## 📊 Monitoring with Prometheus and Grafana

The application integrates Prometheus and Grafana for monitoring.

**Prometheus:**
- Collects application metrics.
- Tracks API request activity.
- Helps monitor API performance.

**Grafana:**
- Visualizes collected metrics.
- Provides monitoring dashboards.
- Helps analyze API behavior and performance.

## ☁️ Deployment

The FastAPI application is deployed using **Render**.

Deployment workflow:

1. Push the project to GitHub.
2. Connect the GitHub repository to Render.
3. Configure the build and start commands.
4. Configure environment variables.
5. Deploy the application.
6. Test the deployed API endpoints.

**Live API:** [Add your Render deployment URL here]

**API Documentation:** [Add your deployed /docs URL here]

## 🔮 Future Improvements

- Add authentication and authorization.
- Introduce automated model retraining.
- Add model versioning and experiment tracking using MLflow.
- Improve caching strategies and cache invalidation.
- Add automated testing using Pytest.
- Implement CI/CD pipelines using GitHub Actions.
- Add advanced monitoring and alerting.
- Improve prediction accuracy through model comparison and hyperparameter tuning.

## 🎯 Learning Outcomes

Through this project, I explored:

- Deploying trained Machine Learning models through REST APIs.
- Integrating FastAPI with a serialized ML model.
- Containerizing Python applications using Docker.
- Implementing Redis-based caching.
- Monitoring API performance using Prometheus and Grafana.
- Deploying Python backend applications to the cloud.

## 👨‍💻 Author

**Sanket Pradhan**

AI/ML Engineer in the making | CSE Student | Python & C++ Developer

Interested in Machine Learning, Deep Learning, Backend Development, and MLOps.

---

⭐ If you find this project interesting, consider giving it a star!