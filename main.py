from fastapi import FastAPI
from api.user_controller import router as user_router
app= FastAPI(
    title="Portfolio API",
    version="1.0.0"
)

@app.get("/")
def health():
    return {"status":"running"}

app.include_router(user_router)