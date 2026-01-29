from fastapi import APIRouter, Depends, HTTPException
from security import verify_token
from metrics_client import metrics_client
from ai_service import ai_service
from typing import Dict, Any

router = APIRouter()

@router.get("/health")
async def health_check():
    return {"status": "healthy", "service": "Backend3"}

@router.get("/energy/insights")
async def get_energy_insights(user: Dict[str, Any] = Depends(verify_token)):
    """
    Fetch metrics from Backend2, calculate energy state, and return insights.
    """
    user_id = user.get("uid")
    if not user_id:
        raise HTTPException(status_code=400, detail="User ID not found in token")

    # 1. Fetch metrics from Backend2
    # We pass None for token for now, or we could pass the incoming token if Backend2 uses same auth
    metrics = await metrics_client.get_latest_metrics(user_id=user_id)
    
    # 2. Run AI energy reasoning
    insights = ai_service.calculate_energy(metrics)
    
    return insights
