import json
import os
from typing import Dict, Any, Optional
from datetime import datetime

class StorageService:
    def __init__(self, storage_file: str = "data/energy_store.json"):
        self.storage_file = storage_file
        self.ensure_storage_dir()
    
    def ensure_storage_dir(self):
        """Ensure the data directory exists."""
        directory = os.path.dirname(self.storage_file)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
        if not os.path.exists(self.storage_file):
            with open(self.storage_file, 'w') as f:
                json.dump({}, f)

    def _load_data(self) -> Dict[str, Any]:
        """Load data from the JSON file."""
        try:
            with open(self.storage_file, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return {}

    def _save_data(self, data: Dict[str, Any]):
        """Save data to the JSON file."""
        with open(self.storage_file, 'w') as f:
            json.dump(data, f, indent=4)

    def save_energy_data(self, user_id: str, energy_data: Dict[str, Any]):
        """Save energy data for a specific user."""
        all_data = self._load_data()
        
        # Add timestamp if not present
        if "timestamp" not in energy_data:
            energy_data["timestamp"] = datetime.utcnow().isoformat()
            
        all_data[user_id] = energy_data
        self._save_data(all_data)

    def get_energy_data(self, user_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve energy data for a specific user."""
        all_data = self._load_data()
        return all_data.get(user_id)

# Global instance
storage_service = StorageService()
