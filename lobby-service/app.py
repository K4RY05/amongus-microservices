from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"service": "lobby", "message": "Auth service working"}
