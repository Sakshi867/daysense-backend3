from typing import List, Dict, Any, Optional

class AIService:
    def calculate_energy(self, metrics: Dict[str, Any]) -> Dict[str, Any]:
        """
        Calculate energy level, state, trend, and suggestions based on metrics.
        """
        tasks_completed = metrics.get("tasks_completed", 0)
        screen_time = metrics.get("screen_time", 0)  # in minutes
        idle_time = metrics.get("idle_time", 0)      # in minutes
        steps = metrics.get("steps", 0)
        
        # Base energy calculation
        # Start with a baseline, adjust based on activity
        energy_score = 50
        
        # Positive factors
        energy_score += (tasks_completed * 5)
        energy_score += (steps / 500) # 500 steps adds 1 point
        
        # Negative/Recovery factors
        # Extended screen time drains energy
        if screen_time > 60:
            energy_score -= ((screen_time - 60) / 10)
        
        # Idle time can be recovery if not excessive (too much might mean lethargy, but keeping simple)
        energy_score += (idle_time / 15)
        
        # Bound between 0-100
        energy_score = max(0, min(100, int(energy_score)))
        
        state = self._get_state(energy_score)
        trend = self._determine_trend(metrics)
        suggestions = self._generate_suggestions(energy_score, state, metrics)
        
        # Bio-Orb attributes
        bio_orb = self._calculate_bio_orb(energy_score, state)
        
        return {
            "currentEnergy": energy_score,
            "energyState": state,
            "energyTrend": trend,
            "suggestions": suggestions,
            "bioOrb": bio_orb,
            "predictedFocus": self._predict_focus_periods(energy_score)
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

    def _calculate_bio_orb(self, score: int, state: str) -> Dict[str, Any]:
        """
        Generate Bio-Orb visualization parameters.
        """
        # Default Flow
        color_hex = "#00BFFF" # Deep Sky Blue
        pulse_rate = "medium" # seconds per beat
        
        if state == "Focus":
            color_hex = "#FFD700" # Gold
            pulse_rate = "fast"
        elif state == "Recharge":
            color_hex = "#98FB98" # Pale Green
            pulse_rate = "slow"
            
        return {
            "color": color_hex,
            "pulseRate": pulse_rate,
            "intensity": score / 100.0,
            "glow": score > 80
        }
        
    def _predict_focus_periods(self, current_energy: int) -> List[Dict[str, str]]:
        """
        Predict future focus periods based on current energy.
        """
        # Mock logic: if energy is high, next 2 hours are good.
        # If energy is low, recommend break then focus.
        predictions = []
        import datetime
        now = datetime.datetime.now()
        
        if current_energy > 60:
            predictions.append({
                "start": (now + datetime.timedelta(minutes=15)).strftime("%H:%M"),
                "end": (now + datetime.timedelta(minutes=135)).strftime("%H:%M"),
                "type": "Deep Work"
            })
        else:
            predictions.append({
                "start": (now + datetime.timedelta(minutes=45)).strftime("%H:%M"),
                "end": (now + datetime.timedelta(minutes=105)).strftime("%H:%M"),
                "type": "Light Work"
            })
            
        return predictions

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
