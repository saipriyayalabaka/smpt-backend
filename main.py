from fastapi import FastAPI
from routers import users, materials
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Stock Manager API")

# Allow frontend to access backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],  # Angular default port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(materials.router, prefix="/materials", tags=["materials"])

@app.get("/")
def root():
    return {"message": "Backend is running 🚀"}
