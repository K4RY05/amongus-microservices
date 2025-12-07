from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"service": "chat", "message": "Auth service working"}
