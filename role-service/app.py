from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"service": "role", "message": "Auth service working"}
