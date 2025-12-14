print(f"DEBUG: Loading api_server from {__file__}")
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from . import models, database
print("DEBUG: Importing routers...")
from .routers import cars, rentals, auth, dashboard
print("DEBUG: Routers imported.")

# Create tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(
    title="Car Rental System API",
    description="API for managing car rentals",
    version="1.0.0"
)

# CORS (Allow frontend)
origins = [
    "http://localhost:5173", # Vite default
    "http://localhost:3000", # React default
    "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

print("DEBUG: Including routers...")
app.include_router(cars.router)
app.include_router(rentals.router)
app.include_router(auth.router)
app.include_router(dashboard.router)
print("DEBUG: Routers included.")

@app.get("/debug")
def debug_root():
    return {"message": "Debug route working", "routes": [route.path for route in app.routes]}
