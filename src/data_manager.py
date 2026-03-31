import pickle
import os

class DataManager:
    @staticmethod
    def save_data(data, filename):
        # Ensure the data directory exists before saving
        os.makedirs("data", exist_ok=True)
        filepath = os.path.join("data", filename)
        
        try:
            with open(filepath, 'wb') as file:
                pickle.dump(data, file)
            print(f">> Data saved to {filename}")
        except Exception as e:
            print(f">> Error saving data: {e}")

    @staticmethod
    def load_data(filename):
        filepath = os.path.join("data", filename)
        
        # Return empty list if first run
        if not os.path.exists(filepath):
            return []
            
        try:
            with open(filepath, 'rb') as file:
                return pickle.load(file)
        except Exception:
            return [] # Return empty list on corruption or error