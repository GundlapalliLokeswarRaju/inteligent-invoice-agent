
from fastapi import FastAPI

app = FastAPI(
    title="Enterprise Intelligent Invoice Processing Agent",
    description="AI-powered enterprise invoice processing system",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to Intelligent Invoice Processing Agent",
        "project": "Enterprise AI Invoice Automation",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "Invoice Processing Agent"
    }
