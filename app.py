from fastapi import FastAPI
from routers import auth, upload

app = FastAPI()

app.include_router(auth.router)
app.include_router(upload.router)

@app.get("/")
def home():
    return {"message": "App Running"}
