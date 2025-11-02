import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.repo_routes import router as repo_router

app = FastAPI(
    title="RepoDash",
    description="GitHub Repository Analytics Dashboard",
    version="0.1.0",
)

# Get allowed origins from environment variable or use defaults
ALLOWED_ORIGINS = os.getenv(
    "ALLOWED_ORIGINS", "http://localhost:3000,http://localhost:5173"
).split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_origin_regex=r"https://.*\.vercel\.app",  # Allow all Vercel deployments
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=[
        "Content-Type",
        "Authorization",
        "Accept",
    ],
)


# Root endpoint
@app.get("/")
async def root():
    """
    Root endpoint
    """
    return {"message": "Welcome to RepoDash!", "status": "online"}


# Health check endpoint
@app.get("/health")
async def health_check():
    """
    Health check endpoint to verify that the API is running properly
    """
    return {"status": "healthy", "version": "0.1.0"}


app.include_router(repo_router)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
