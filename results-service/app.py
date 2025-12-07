from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"service": "results", "message": "Auth service working"}
