from fastapi import FastAPI
from app.routes.national_id import router as national_id_router

app = FastAPI(
    title="Egyptian National ID Service",
    description="API service for validating and extracting data from Egyptian National IDs",
    version="1.0.0"
)

app.include_router(national_id_router)


@app.get("/")
def health_check():
    return {"status": "service is running"}
