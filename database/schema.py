"""
GObot Database Schema — Pydantic + SQLAlchemy Models
Defines the canonical data shapes for fuel, toll, trip, and user entities.
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict
from datetime import datetime
from enum import Enum


# ─── Enums ────────────────────────────────────────────────────────────

class FuelType(str, Enum):
    GASOLINE_91 = "gasoline_91"
    GASOLINE_95 = "gasoline_95"
    GASOLINE_97 = "gasoline_97"
    DIESEL = "diesel"
    PREMIUM_DIESEL = "premium_diesel"


class FuelBrand(str, Enum):
    SHELL = "shell"
    PETRON = "petron"
    CALTEX = "caltex"
    PHOENIX = "phoenix"
    SEAOIL = "seaoil"
    UNIOIL = "unioil"
    PTT = "ptt"
    CLEANFUEL = "cleanfuel"
    TOTAL = "total"
    JETTI = "jetti"


class Expressway(str, Enum):
    NLEX = "nlex"
    SLEX = "slex"
    SKYWAY = "skyway"
    TPLEX = "tplex"
    SCTEX = "sctex"
    CALAX = "calax"
    MCX = "mcx"
    CAVITEX = "cavitex"
    NAIAX = "naiax"
    STAR_TOLLWAY = "star_tollway"


class VehicleClass(int, Enum):
    CLASS_1 = 1   # Cars, jeepneys, vans
    CLASS_2 = 2   # Buses, trucks (2-axle)
    CLASS_3 = 3   # Large trucks (3+ axle)


# ─── Fuel Models ──────────────────────────────────────────────────────

class FuelPrice(BaseModel):
    brand: FuelBrand
    fuel_type: FuelType
    price_php: float = Field(..., gt=0, description="Price per liter in PHP")
    station_name: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    city: Optional[str] = None
    province: Optional[str] = None
    source_url: Optional[str] = None
    scraped_at: datetime = Field(default_factory=datetime.now)


class FuelPriceDataset(BaseModel):
    prices: List[FuelPrice]
    last_updated: datetime = Field(default_factory=datetime.now)
    source_count: int = 0
    record_count: int = 0


# ─── Toll Models ──────────────────────────────────────────────────────

class TollEntry(BaseModel):
    expressway: Expressway
    entry_point: str
    exit_point: str
    vehicle_class: VehicleClass = VehicleClass.CLASS_1
    toll_fee_php: float = Field(..., ge=0)
    distance_km: Optional[float] = None


class TollMatrix(BaseModel):
    entries: List[TollEntry]
    last_updated: datetime = Field(default_factory=datetime.now)
    expressway_count: int = 0


# ─── Trip Models ──────────────────────────────────────────────────────

class TripWaypoint(BaseModel):
    name: str
    latitude: float
    longitude: float
    is_fuel_stop: bool = False
    is_rest_stop: bool = False


class TripRoute(BaseModel):
    origin: TripWaypoint
    destination: TripWaypoint
    waypoints: List[TripWaypoint] = []
    total_distance_km: float = 0.0
    estimated_duration_min: float = 0.0
    total_toll_php: float = 0.0
    total_fuel_cost_php: float = 0.0
    total_estimated_cost_php: float = 0.0
    expressways_used: List[Expressway] = []
    polyline: Optional[str] = None


class TripPlanRequest(BaseModel):
    origin_lat: float
    origin_lng: float
    destination_lat: float
    destination_lng: float
    vehicle_fuel_type: FuelType = FuelType.GASOLINE_95
    vehicle_consumption_km_l: float = Field(default=10.0, gt=0)
    vehicle_class: VehicleClass = VehicleClass.CLASS_1
    prefer_expressway: bool = True
    max_budget_php: Optional[float] = None


class TripPlanResponse(BaseModel):
    routes: List[TripRoute]
    cheapest_route_index: int = 0
    fastest_route_index: int = 0
    recommended_fuel_stops: List[FuelPrice] = []
    budget_breakdown: Dict[str, float] = {}


# ─── User Models ──────────────────────────────────────────────────────

class UserProfile(BaseModel):
    uid: str
    display_name: Optional[str] = None
    email: Optional[str] = None
    vehicle_name: Optional[str] = None
    vehicle_fuel_type: FuelType = FuelType.GASOLINE_95
    vehicle_consumption_km_l: float = 10.0
    home_lat: Optional[float] = None
    home_lng: Optional[float] = None
    created_at: datetime = Field(default_factory=datetime.now)


class SavedTrip(BaseModel):
    trip_id: str
    user_uid: str
    route: TripRoute
    created_at: datetime = Field(default_factory=datetime.now)
    notes: Optional[str] = None
