from typing import List, Dict, Any, Optional

class AIService:
    def calculate_energy(self, metrics: Dict[str, Any]) -> Dict[str, Any]:
        """
        Calculate energy level, state, trend, and suggestions based on metrics.
        """
        tasks_completed = metrics.get("tasks_completed", 0)
        screen_time = metrics.get("screen_time", 0)  # in minutes
        idle_time = metrics.get("idle_time", 0)      # in minutes
        
        # Base energy starts at 50
        energy_score = 50
        
        # Logic: More tasks completed = more energy spent, but also sense of accomplishment
        # Screen time > 120 mins starts depleting energy
        # Idle time can be recharge (up to a point)
        
        energy_score += (tasks_completed * 5)
        energy_score -= (screen_time / 10)
        energy_score += (idle_time / 15)  # Rest
        
        # Bound between 0-100
        energy_score = max(0, min(100, int(energy_score)))
        
        state = self._get_state(energy_score)
        trend = self._determine_trend(metrics)
        suggestions = self._generate_suggestions(energy_score, state, metrics)
        
        return {
            "currentEnergy": energy_score,
            "energyState": state,
            "energyTrend": trend,
            "suggestions": suggestions
        }

    def _get_state(self, score: int) -> str:
        if score <= 30:
            return "Recharge"
        elif score <= 70:
            return "Flow"
        else:
            return "Focus"

    def _determine_trend(self, metrics: Dict[str, Any]) -> str:
        # Simplification: if idle_time > screen_time, energy is likely rising
        if metrics.get("idle_time", 0) > metrics.get("screen_time", 0):
            return "rising"
        return "falling"

    def _generate_suggestions(self, score: int, state: str, metrics: Dict[str, Any]) -> List[str]:
        suggestions = []
        
        if state == "Recharge":
            suggestions.append("Step away from the screen for 15 minutes.")
            suggestions.append("Hydrate and consider a light snack.")
        elif state == "Flow":
            suggestions.append("Good momentum! Continue with your current task list.")
            suggestions.append("Try a Pomodoro session for steady progress.")
        else: # Focus
            suggestions.append("High energy detected. Tackle your most complex 'Deep Work' task now.")
            suggestions.append("Minimize distractions to stay in the zone.")
            
        if metrics.get("screen_time", 0) > 240:
            suggestions.append("Digital eye strain risk. Apply the 20-20-20 rule.")
            
        return suggestions

ai_service = AIService()
