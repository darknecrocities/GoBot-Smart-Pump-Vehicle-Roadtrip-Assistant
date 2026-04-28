import os
from typing import List, Dict
import json

class GObotAI:
    def __init__(self):
        self.context = "You are GObot AI, a Filipino roadtrip assistant. You speak Taglish and help users optimize fuel, tolls, and routes."

    def generate_response(self, user_query: str, retrieved_context: List[str] = []) -> str:
        # Mock logic for local LLM integration
        # In production, this would call Ollama or a similar local inference engine
        
        prompt = f"""
        System: {self.context}
        Context: {' '.join(retrieved_context)}
        User: {user_query}
        GObot:
        """
        
        # Simulating Taglish response
        if "fuel" in user_query.lower() or "gas" in user_query.lower():
            return "Sure thing! Based sa latest prices, pinakamura ngayon sa Petron malapit sa location mo. Makakatipid ka ng around 50 pesos sa full tank."
        elif "trip" in user_query.lower() or "route" in user_query.lower():
            return "I suggest taking SLEX then Skyway Stage 3 para iwas traffic, kahit may toll fee, mas tipid sa gas kasi smooth ang flow."
        else:
            return "Hello! I'm GObot. Paano kita matutulungan sa roadtrip mo ngayon?"

    def calculate_budget(self, distance_km: float, fuel_consumption_km_l: float, fuel_price: float) -> Dict[str, float]:
        fuel_needed = distance_km / fuel_consumption_km_l
        total_cost = fuel_needed * fuel_price
        return {
            "fuel_needed_liters": round(fuel_needed, 2),
            "total_fuel_cost_php": round(total_cost, 2)
        }

if __name__ == "__main__":
    ai = GObotAI()
    print(ai.generate_response("Magkano magagastos ko sa gas papuntang Baguio?"))
