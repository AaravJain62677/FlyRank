from fastapi import FastAPI
from datetime import datetime, timezone

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello, world!"}

@app.get("/time")
def time():
    return {"server_time": datetime.now(timezone.utc).isoformat()}