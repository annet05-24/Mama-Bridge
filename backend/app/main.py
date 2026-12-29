
from fastapi import FastAPI

# Create the FastAPI application
app = FastAPI(
    title="MAMA BRIDGE API",
    description="An API connecting young mothers to opportunities and support.",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to MAMA BRIDGE API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
