from fastapi import FastAPI
from app.routers import data_routes

app=FastAPI(title="AI Suppiy chain system")

app.include_router(data_routes.router)
app.include_router(data_routes.router)