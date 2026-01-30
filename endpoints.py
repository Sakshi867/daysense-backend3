from fastapi import APIRouter, Depends, HTTPException, Body
from security import verify_token
from metrics_client import metrics_client
from ai_service import ai_service
from storage import storage_service
from typing import Dict, Any, Optional
from pydantic import BaseModel

router = APIRouter()

class BehavioralMetrics(BaseModel):
    tasks_completed: int = 0
    screen_time: int = 0 # minutes
    idle_time: int = 0
    steps: int = 0
    timestamp: Optional[str] = None

@router.get("/health")
async def health_check():
    return {"status": "healthy", "service": "Backend3"}

@router.post("/energy/update")
async def update_energy_state(
    metrics: BehavioralMetrics,
    user: Dict[str, Any] = Depends(verify_token)
):
    """
    Receive metrics, calculate energy state, store it, and return insights.
    """
    user_id = user.get("uid")
    if not user_id:
        raise HTTPException(status_code=400, detail="User ID not found in token")

    # Convert Pydantic model to dict
    metrics_dict = metrics.model_dump()
    
    # Run AI energy reasoning
    insights = ai_service.calculate_energy(metrics_dict)
    
    # Add timestamp to result
    import datetime
    insights["lastUpdated"] = datetime.datetime.utcnow().isoformat()
    
    # Store the result
    storage_service.save_energy_data(user_id, insights)
    
    return insights

@router.get("/energy/insights")
async def get_energy_insights(user: Dict[str, Any] = Depends(verify_token)):
    """
    Retrieve the latest calculated energy insights for the user.
    """
    user_id = user.get("uid")
    if not user_id:
        raise HTTPException(status_code=400, detail="User ID not found in token")

    # 1. Try to get from local storage
    stored_data = storage_service.get_energy_data(user_id)
    if stored_data:
        return stored_data
        
    # 2. Fallback: Fetch from Backend2 if not found locally (Backward Compatibility)
    try:
        metrics = await metrics_client.get_latest_metrics(user_id=user_id)
        insights = ai_service.calculate_energy(metrics)
        # Check if we should save this fallback calculation? 
        # For now, let's just return it, or save it effectively initializing the user.
        storage_service.save_energy_data(user_id, insights)
        return insights
    except Exception as e:
        # If both fail, return default/empty state
        print(f"Error fetching from metrics client: {e}")
        return {
            "currentEnergy": 50,
            "energyState": "Unknown", 
            "message": "No data available yet. Please perform activity or wait for updates."
        }
