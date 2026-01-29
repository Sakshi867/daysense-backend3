import httpx
from config import settings
from fastapi import HTTPException
from typing import Dict, Any

class MetricsClient:
    def __init__(self):
        self.base_url = settings.BACKEND2_BASE_URL.rstrip('/')

    async def get_latest_metrics(self, user_id: str, token: str = None) -> Dict[str, Any]:
        """
        Fetch latest metrics from Backend2 for a specific user.
        """
        headers = {}
        if token:
            headers["Authorization"] = f"Bearer {token}"

        async with httpx.AsyncClient() as client:
            try:
                # Assuming Backend2 has an endpoint /metrics/latest?user_id=...
                # Or it uses the token to identify the user
                url = f"{self.base_url}/metrics/latest"
                response = await client.get(url, headers=headers, params={"user_id": user_id})
                
                if response.status_code == 404:
                    # Return default metrics if none found
                    return {
                        "tasks_completed": 0,
                        "screen_time": 0,
                        "idle_time": 0,
                        "energy_score": None
                    }
                
                response.raise_for_status()
                return response.json()
            except httpx.HTTPError as e:
                print(f"Error fetching metrics from Backend2: {e}")
                # For resilience, return minimal metrics instead of crashing
                return {
                    "tasks_completed": 0,
                    "screen_time": 0,
                    "idle_time": 0,
                    "energy_score": None
                }

    async def get_daily_metrics(self, user_id: str, date: str) -> Dict[str, Any]:
        """
        Fetch daily metrics for a specific date.
        """
        async with httpx.AsyncClient() as client:
            try:
                url = f"{self.base_url}/metrics/daily"
                response = await client.get(url, params={"user_id": user_id, "date": date})
                response.raise_for_status()
                return response.json()
            except httpx.HTTPError:
                return {}

metrics_client = MetricsClient()
