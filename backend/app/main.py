
from fastapi import FastAPI
from app.api.vendors import router as vendor_router
from app.api.invoices import router as invoice_router

app = FastAPI(
    title="Enterprise Intelligent Invoice Processing Agent",
    description="AI-powered enterprise invoice processing system",
    version="1.0.0"
)
app.include_router(vendor_router)
app.include_router(invoice_router)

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
