from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"service": "tasks", "message": "Auth service working"}
