from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello API!"}

@app.get("/hello")
def hello():
    return {"message": "Hello, API!"}

@app.post("/post")
def create_data(data: dict):
    return {
        "message": "Data received successfully!",
        "received_data": data
    }