from backend.app.api.auth import router as auth_router
# Import FastAPI to create API endpoints and handle HTTP requests and responses.
from fastapi import FastAPI

# Create the FastAPI application
app = FastAPI(
    title="QueryWise API",
    description="AI-Powered Text-to-SQL Interface with Guardrails and Hallucination Detection",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to QueryWise!",
        "status": "running"
    }


# Health-check endpoint: allows clients to verify that the API is running.
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "QueryWise"
    }

# Include the authentication router for user registration and login endpoints.
app.include_router(
    auth_router,
    prefix="/auth",
    tags=["Authentication"]
)