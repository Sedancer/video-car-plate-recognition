from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import observations, vehicles

app = FastAPI(title="Vehicle Tracker API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(observations.router)
app.include_router(vehicles.router)