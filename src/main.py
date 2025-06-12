from fastapi import FastAPI

from api.repo_routes import router as repo_router

app = FastAPI(
    title="RepoDash",
    description="GitHub Repository Analytics Dashboard",
    version="0.1.0",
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
