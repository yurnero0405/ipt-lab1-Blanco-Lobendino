# FastAPI GET and POST Request Testing

A simple API built with FastAPI and tested using Postman.

## Requirements

- Python 3
- FastAPI
- Uvicorn
- Postman

## Setup

```bash
pip install fastapi uvicorn
uvicorn main:app --reload
```

The server runs at `http://127.0.0.1:8000`.

## Source Code (main.py)

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello API!"}

@app.post("/post")
def create_data(data: dict):
    return {
        "message": "Data received successfully!",
        "received_data": data
    }
```

## Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/` | Returns a greeting message |
| POST | `/post` | Receives JSON data and returns it |

## Testing in Postman

### GET Request

URL: `http://127.0.0.1:8000/`

Expected status: `200 OK`

```json
{
    "message": "Hello API!"
}
```

### POST Request

URL: `http://127.0.0.1:8000/post`

Body (raw, JSON):

```json
{
    "name": "Alan",
    "course": "BSIT",
    "year": 3
}
```

Expected status: `200 OK`

```json
{
    "message": "Data received successfully!",
    "received_data": {
        "name": "Alan",
        "course": "BSIT",
        "year": 3
    }
}
```