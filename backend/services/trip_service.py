from ..database.firebase import db
from ..models.schemas import TripRequest, TripResponse
import random  # Mocking logic for now as per instructions (focus on APIs and logic)

class TripService:
    @staticmethod
    async def calculate_trip(request: TripRequest) -> TripResponse:
        # Business Logic for Trip Calculations
        # In a real app, this would call Google Maps API or OSRM
        # For now, we simulate logic based on provided efficiency
        
        distance = random.uniform(50, 500)  # Simulated km
        duration = distance * 1.2  # Simulated minutes
        
        # Simulated fuel cost (Realistic PHP price ~ April 2026)
        avg_fuel_price = 65.50  # PHP per liter
        fuel_needed = distance / request.vehicle_efficiency
        total_fuel_cost = fuel_needed * avg_fuel_price
        
        # Simulated toll fees
        total_toll_fees = random.choice([0, 155.00, 220.00, 450.00])
        
        return TripResponse(
            distance_km=round(distance, 2),
            estimated_duration_min=round(duration, 2),
            total_fuel_cost=round(total_fuel_cost, 2),
            total_toll_fees=total_toll_fees,
            total_estimated_cost=round(total_fuel_cost + total_toll_fees, 2),
            gas_stations_on_route=["Shell Central", "Petron Expressway", "Caltex North"]
        )

    @staticmethod
    async def get_gas_stations(lat: float, lon: float):
        # Fetch from Firestore with fallback
        try:
            stations_ref = db.collection("gas_stations")
            # In real case: Use Geo-queries
            docs = stations_ref.limit(10).stream()
            
            results = []
            for doc in docs:
                results.append(doc.to_dict())
            
            if results:
                return results
        except Exception as e:
            print(f"Firestore Error (falling back to mock): {e}")
        
        # Fallback Mock data
        return [
            {"id": "1", "name": "Shell Station A", "address": "123 Main St", "lat": lat + 0.01, "lon": lon + 0.01},
            {"id": "2", "name": "Petron Station B", "address": "456 Side St", "lat": lat - 0.01, "lon": lon - 0.01}
        ]

