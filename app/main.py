from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from app.routers import customers, invoices

app = FastAPI(
    title="Business CRM",
    description="REST API for managing customers and their invoices.",
    version="1.1.0",
)

app.include_router(customers.router)
app.include_router(invoices.router)


@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")


@app.get("/health", tags=["meta"])
def health():
    return {"status": "ok"}
