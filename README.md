# Public ML API Deployment using FastAPI, Ngrok, and Heroku

This project demonstrates how to deploy a Machine Learning Insurance Cost Prediction model as a public API using FastAPI, Ngrok, Google Colab, and Heroku.

The trained Machine Learning model is loaded using Pickle and exposed through FastAPI endpoints. Ngrok is used to generate temporary public URLs for testing, while Heroku deployment was explored for cloud hosting and public API accessibility.

The API implementation uses FastAPI, Pydantic validation, and a trained regression model saved as a `.sav` file.

---

# Features

- Machine Learning model deployment
- Public API deployment
- FastAPI backend
- Google Colab integration
- Ngrok public tunneling
- Heroku deployment workflow
- Swagger UI API testing
- JSON request handling
- Real-time insurance cost prediction
- Pickle model loading

---

# Technologies Used

- Python
- FastAPI
- Uvicorn
- Scikit-learn
- Pandas
- NumPy
- Pickle
- Ngrok
- Google Colab
- Heroku
- Pydantic

# API Endpoints

## Home Endpoint

```python
GET /
```

Returns:

```json
{
  "message": "Insurance API is running"
}
```

---

## Prediction Endpoint

```python
POST /insurance_prediction
```

This endpoint accepts insurance-related data and predicts the insurance cost.

---

# Sample Request

```json
{
  "age": 18,
  "sex": 0,
  "bmi": 33.77,
  "children": 1,
  "smoker": 1,
  "region": 0
}
```

---

# Running the Project

## Install Required Libraries

```bash
pip install fastapi uvicorn pyngrok nest-asyncio scikit-learn pandas numpy
```

---

## Start Ngrok Tunnel

```python
from pyngrok import ngrok

ngrok.set_auth_token("YOUR_NGROK_TOKEN")

public_url = ngrok.connect(8000)
print(public_url.public_url)
```

---

## Run FastAPI Server

```python
import nest_asyncio
import uvicorn

nest_asyncio.apply()

config = uvicorn.Config(app, host="0.0.0.0", port=8000)
server = uvicorn.Server(config)

await server.serve()
```

---

# Deployment Platforms

This project was tested and deployed using:

- Google Colab
- Ngrok
- Heroku
- FastAPI

---

# Swagger API Documentation

After deployment, open:

```text
PUBLIC_URL/docs
```

Example:

```text
https://example.ngrok-free.app/docs
```

---

# Screenshots

## Public API URL
Shows the generated public Ngrok URL.

## Swagger UI
Shows FastAPI interactive API testing interface.

## Prediction Output
Shows real-time insurance prediction results.

---

# Important Note

Ngrok public URLs are temporary and may change after restarting the session.

---

# Future Improvements

- Deploy on AWS or Render
- Add frontend web interface
- Docker containerization
- CI/CD pipeline integration
- Authentication and API security
- Cloud database integration

Developed as part of Machine Learning model deployment practice using FastAPI, Ngrok, Google Colab, and Heroku.
