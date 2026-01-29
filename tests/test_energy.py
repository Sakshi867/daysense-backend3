import pytest
from ai_service import ai_service

def test_calculate_energy_focus():
    metrics = {
        "tasks_completed": 10,
        "screen_time": 60,
        "idle_time": 30
    }
    # 50 + (10*5) - (60/10) + (30/15) = 50 + 50 - 6 + 2 = 96
    result = ai_service.calculate_energy(metrics)
    assert result["currentEnergy"] == 96
    assert result["energyState"] == "Focus"
    assert "Focus on deep work" in str(result["suggestions"]) or "Deep Work" in str(result["suggestions"])

def test_calculate_energy_recharge():
    metrics = {
        "tasks_completed": 0,
        "screen_time": 300,
        "idle_time": 0
    }
    # 50 + 0 - (300/10) + 0 = 20
    result = ai_service.calculate_energy(metrics)
    assert result["currentEnergy"] == 20
    assert result["energyState"] == "Recharge"
    assert "Step away from the screen" in str(result["suggestions"])

def test_calculate_energy_flow():
    metrics = {
        "tasks_completed": 2,
        "screen_time": 100,
        "idle_time": 15
    }
    # 50 + 10 - 10 + 1 = 51
    result = ai_service.calculate_energy(metrics)
    assert result["currentEnergy"] == 51
    assert result["energyState"] == "Flow"

def test_trend_rising():
    metrics = {
        "screen_time": 30,
        "idle_time": 60
    }
    result = ai_service.calculate_energy(metrics)
    assert result["energyTrend"] == "rising"

def test_trend_falling():
    metrics = {
        "screen_time": 120,
        "idle_time": 30
    }
    result = ai_service.calculate_energy(metrics)
    assert result["energyTrend"] == "falling"
