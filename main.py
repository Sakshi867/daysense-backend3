from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from endpoints import router
from config import settings

app = FastAPI(
    title=settings.APP_NAME,
    description="Backend service for DaySense AI energy reasoning",
    version="1.0.0",
    debug=settings.DEBUG
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
