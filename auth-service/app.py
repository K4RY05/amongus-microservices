from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"service": "auth", "message": "Auth service working"}
