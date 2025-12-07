from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"service": "gateway", "message": "Auth service working"}
