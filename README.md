# 🚗 Car Price Prediction System
### Machine Learning | FastAPI | Python | Data Science

An intelligent **Car Price Prediction System** that estimates the resale value of a car based on its specifications and features using Machine Learning. The project integrates a trained ML model with a FastAPI backend to provide fast, reliable, and real-time predictions.

---

## 🌟 Project Overview

Buying or selling a used car can be challenging when determining its fair market value. This project aims to simplify the process by using Machine Learning to predict car prices based on important factors such as:

- Brand and Model
- Manufacturing Year
- Present Market Price
- Kilometers Driven
- Fuel Type
- Seller Type
- Transmission Type
- Previous Owners

The trained model learns patterns from historical car data and predicts an estimated selling price based on user input.

## ✨ Key Features

- 🤖 **Machine Learning Integration:** Predicts car prices using a trained ML model.
- ⚡ **FastAPI Backend:** Provides high-performance REST API endpoints.
- 📊 **Data Preprocessing:** Handles categorical features and prepares data for prediction.
- 🎯 **Real-Time Predictions:** Generates price estimates from user-provided car details.
- 🔌 **RESTful API:** Makes model predictions accessible through HTTP requests.
- 📖 **Interactive API Documentation:** Supports Swagger UI for easy API testing.
- 🧩 **Modular Architecture:** Separates model training, preprocessing, and API logic.

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| Data Analysis | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Backend Framework | FastAPI |
| API Server | Uvicorn |
| Model Serialization | Joblib / Pickle |
| API Testing | Swagger UI / Postman |
| Version Control | Git & GitHub |

## 🏗️ Project Architecture

```text
              User Input
                  |
                  ▼
          FastAPI Backend
                  |
                  ▼
         Input Validation
              (Pydantic)
                  |
                  ▼
        Data Preprocessing
                  |
                  ▼
          Trained ML Model
                  |
                  ▼
          Price Prediction
                  |
                  ▼
          JSON API Response
```

## 📂 Project Structure

```text
Car-Price-Prediction/
│
├── dataset/
│   └── car_data.csv
│
├── models/
│   └── car_price_model.pkl
│
├── notebooks/
│   └── model_training.ipynb
│
├── app/
│   ├── main.py
│   ├── schemas.py
│   └── model.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

*Note: Adjust the folder structure according to your actual repository.*

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd Car-Price-Prediction
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

**Windows CMD:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the FastAPI Server

```bash
uvicorn app.main:app --reload
```

### 7. Access API Documentation

Open your browser and visit:

```text
http://127.0.0.1:8000/docs
```

You can interactively test the prediction API using Swagger UI.

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | API health check |
| POST | `/predict` | Predict car selling price |

### Example Prediction Request

```json
{
    "year": 2018,
    "present_price": 8.5,
    "kms_driven": 25000,
    "fuel_type": "Petrol",
    "seller_type": "Dealer",
    "transmission": "Manual",
    "owner": 0
}
```

*Example input — adapt the fields to match your actual API schema.*

## 📈 Machine Learning Workflow

1. **Data Collection:** Load the historical car dataset.
2. **Exploratory Data Analysis:** Understand distributions, correlations, and feature relationships.
3. **Data Preprocessing:** Handle categorical variables and prepare features.
4. **Feature Engineering:** Select relevant features for price prediction.
5. **Model Training:** Train and evaluate suitable regression algorithms.
6. **Model Evaluation:** Compare model performance using regression metrics.
7. **Model Serialization:** Save the trained model for reuse.
8. **API Integration:** Connect the trained model with FastAPI for real-time inference.

## 🎯 Project Objectives

- Apply Machine Learning concepts to a real-world regression problem.
- Build and integrate an ML model with a production-oriented backend framework.
- Understand REST API development and model deployment workflows.
- Create a modular and scalable ML application.

## 🚀 Future Improvements

- Develop an interactive frontend using HTML, CSS, and JavaScript.
- Deploy the application on a cloud platform.
- Add more car brands and updated market datasets.
- Implement model monitoring and prediction logging.
- Build a user-friendly dashboard for price analysis.
- Integrate a PostgreSQL database to store prediction history.

## 👨‍💻 Author

**Sanket Pradhan**

B.Tech | Computer Science & Engineering

Interested in Machine Learning, Artificial Intelligence, Backend Development, and Data Science.

---

⭐ If you find this project interesting, consider giving this repository a star!

**Built with Python, Machine Learning & FastAPI.**