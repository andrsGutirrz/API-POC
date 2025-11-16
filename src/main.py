from fastapi import FastAPI, Query, HTTPException
from typing import Optional
from dotenv import load_dotenv
from src.service.time import get_current_time, get_greeting_message
from src.service.feature_flag_manager import check_feature_flag

# Load environment variables from .env file
load_dotenv()

app = FastAPI(title="Hello World API", version="1.0.0")


@app.get("/healthz")
async def healthz():
    """Health check endpoint for Kubernetes"""
    return {"status": "healthy"}


@app.get("/now")
async def get_now():
    """Returns current Costa Rica time in ISO format"""
    return {"now": get_current_time()}


@app.get("/hello")
async def hello(name: Optional[str] = Query(None, description="Name to greet")):
    """Returns a greeting based on current time of day in Costa Rica timezone"""
    message = get_greeting_message(name)
    return {"message": message}


@app.get("/ff-check")
async def ff_check(ff: str = Query(..., description="Feature flag key to check")):
    """Check a feature flag value in LaunchDarkly"""
    result = check_feature_flag(ff)
    
    if result is None:
        raise HTTPException(
            status_code=500,
            detail="Failed to initialize LaunchDarkly client. Please check your SDK key configuration."
        )
    
    return result

