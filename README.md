# IoT Cloud AI – Environmental Monitoring

## Project Description
This project uses Machine Learning and FastAPI to predict environmental conditions based on temperature and humidity data.

The objective is to classify environmental conditions into three categories:
- Normal
- Abnormal
- Critical

## Technologies
- Python
- Pandas
- Scikit-learn
- Random Forest
- FastAPI
- Uvicorn
- Joblib

## Machine Learning Model
A Random Forest Classifier is trained using temperature and humidity measurements.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| POST | `/predict` | Predict environmental condition |

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the API:

```bash
uvicorn main:app --reload
```

Open Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

## Project Status
Machine Learning model trained and saved. FastAPI implementation completed. Cloud deployment in progress.
