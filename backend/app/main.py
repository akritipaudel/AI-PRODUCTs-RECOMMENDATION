from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import recommend

app = FastAPI(title="AI Furniture Recommender")

# Allow frontend requests
origins = [
    "http://localhost:5173",  # your Vite frontend
    "http://127.0.0.1:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include your routes
app.include_router(recommend.router, prefix="/api")

@app.get("/")
def root():
    return {"message": "Backend is running!"}
