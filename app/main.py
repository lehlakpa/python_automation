from fastapi import FastAPI
from app.routes import generate_route, user_route

app = FastAPI(
    title="FastAPI Backend",
    description="Python REST API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "success": True,
        "message": "FastAPI Server is Running"
    }

app.include_router(user_route.router)
app.include_router(generate_route.router)
