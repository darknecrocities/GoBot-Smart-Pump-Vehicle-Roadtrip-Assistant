"""
GObot Seed Data — Realistic Philippine fuel & toll data for development.
This provides fallback data when scrapers cannot reach live sources.
"""

import json
from datetime import datetime
from pathlib import Path

DB_DIR = Path(__file__).parent


# ─── Seed Fuel Prices (PHP per liter, April 2026 estimates) ──────────

SEED_FUEL_PRICES = {
    "last_updated": datetime.now().isoformat(),
    "source": "seed_data",
    "prices": [
        # Shell
        {"brand": "shell", "fuel_type": "gasoline_91", "price_php": 62.86, "city": "Metro Manila"},
        {"brand": "shell", "fuel_type": "gasoline_95", "price_php": 69.86, "city": "Metro Manila"},
        {"brand": "shell", "fuel_type": "gasoline_97", "price_php": 76.36, "city": "Metro Manila"},
        {"brand": "shell", "fuel_type": "diesel", "price_php": 55.61, "city": "Metro Manila"},
        {"brand": "shell", "fuel_type": "premium_diesel", "price_php": 62.61, "city": "Metro Manila"},
        # Petron
        {"brand": "petron", "fuel_type": "gasoline_91", "price_php": 62.56, "city": "Metro Manila"},
        {"brand": "petron", "fuel_type": "gasoline_95", "price_php": 69.56, "city": "Metro Manila"},
        {"brand": "petron", "fuel_type": "gasoline_97", "price_php": 79.56, "city": "Metro Manila"},
        {"brand": "petron", "fuel_type": "diesel", "price_php": 55.31, "city": "Metro Manila"},
        {"brand": "petron", "fuel_type": "premium_diesel", "price_php": 62.36, "city": "Metro Manila"},
        # Caltex
        {"brand": "caltex", "fuel_type": "gasoline_91", "price_php": 62.71, "city": "Metro Manila"},
        {"brand": "caltex", "fuel_type": "gasoline_95", "price_php": 69.71, "city": "Metro Manila"},
        {"brand": "caltex", "fuel_type": "gasoline_97", "price_php": 73.71, "city": "Metro Manila"},
        {"brand": "caltex", "fuel_type": "diesel", "price_php": 55.46, "city": "Metro Manila"},
        # Phoenix
        {"brand": "phoenix", "fuel_type": "gasoline_91", "price_php": 60.05, "city": "Metro Manila"},
        {"brand": "phoenix", "fuel_type": "gasoline_95", "price_php": 67.05, "city": "Metro Manila"},
        {"brand": "phoenix", "fuel_type": "diesel", "price_php": 53.55, "city": "Metro Manila"},
        # Seaoil
        {"brand": "seaoil", "fuel_type": "gasoline_91", "price_php": 59.86, "city": "Metro Manila"},
        {"brand": "seaoil", "fuel_type": "gasoline_95", "price_php": 66.71, "city": "Metro Manila"},
        {"brand": "seaoil", "fuel_type": "diesel", "price_php": 52.71, "city": "Metro Manila"},
        # Unioil
        {"brand": "unioil", "fuel_type": "gasoline_91", "price_php": 60.69, "city": "Metro Manila"},
        {"brand": "unioil", "fuel_type": "gasoline_95", "price_php": 67.69, "city": "Metro Manila"},
        {"brand": "unioil", "fuel_type": "diesel", "price_php": 53.89, "city": "Metro Manila"},
        # Cleanfuel
        {"brand": "cleanfuel", "fuel_type": "gasoline_91", "price_php": 58.89, "city": "Metro Manila"},
        {"brand": "cleanfuel", "fuel_type": "gasoline_95", "price_php": 66.39, "city": "Metro Manila"},
        {"brand": "cleanfuel", "fuel_type": "diesel", "price_php": 52.39, "city": "Metro Manila"},
        # PTT
        {"brand": "ptt", "fuel_type": "gasoline_91", "price_php": 61.36, "city": "Metro Manila"},
        {"brand": "ptt", "fuel_type": "gasoline_95", "price_php": 68.36, "city": "Metro Manila"},
        {"brand": "ptt", "fuel_type": "diesel", "price_php": 54.11, "city": "Metro Manila"},
    ]
}


# ─── Seed Toll Matrix (Class 1 vehicles, PHP) ────────────────────────

SEED_TOLL_MATRIX = {
    "last_updated": datetime.now().isoformat(),
    "source": "seed_data",
    "entries": [
        # NLEX
        {"expressway": "nlex", "entry_point": "Balintawak", "exit_point": "Meycauayan", "toll_fee_php": 63, "vehicle_class": 1, "distance_km": 10.2},
        {"expressway": "nlex", "entry_point": "Balintawak", "exit_point": "Marilao", "toll_fee_php": 93, "vehicle_class": 1, "distance_km": 18.5},
        {"expressway": "nlex", "entry_point": "Balintawak", "exit_point": "Bocaue", "toll_fee_php": 93, "vehicle_class": 1, "distance_km": 22.0},
        {"expressway": "nlex", "entry_point": "Balintawak", "exit_point": "Sta. Rita", "toll_fee_php": 152, "vehicle_class": 1, "distance_km": 32.0},
        {"expressway": "nlex", "entry_point": "Balintawak", "exit_point": "San Fernando", "toll_fee_php": 198, "vehicle_class": 1, "distance_km": 55.0},
        {"expressway": "nlex", "entry_point": "Balintawak", "exit_point": "Dau (Angeles)", "toll_fee_php": 248, "vehicle_class": 1, "distance_km": 72.0},
        # SLEX
        {"expressway": "slex", "entry_point": "Alabang", "exit_point": "Susana Heights", "toll_fee_php": 36, "vehicle_class": 1, "distance_km": 3.0},
        {"expressway": "slex", "entry_point": "Alabang", "exit_point": "Mamplasan", "toll_fee_php": 56, "vehicle_class": 1, "distance_km": 8.0},
        {"expressway": "slex", "entry_point": "Alabang", "exit_point": "Sta. Rosa", "toll_fee_php": 86, "vehicle_class": 1, "distance_km": 16.0},
        {"expressway": "slex", "entry_point": "Alabang", "exit_point": "Cabuyao", "toll_fee_php": 112, "vehicle_class": 1, "distance_km": 25.0},
        {"expressway": "slex", "entry_point": "Alabang", "exit_point": "Calamba", "toll_fee_php": 145, "vehicle_class": 1, "distance_km": 36.0},
        {"expressway": "slex", "entry_point": "Alabang", "exit_point": "Sto. Tomas", "toll_fee_php": 194, "vehicle_class": 1, "distance_km": 52.0},
        # Skyway Stage 3
        {"expressway": "skyway", "entry_point": "Buendia", "exit_point": "Balintawak", "toll_fee_php": 274, "vehicle_class": 1, "distance_km": 18.0},
        {"expressway": "skyway", "entry_point": "Buendia", "exit_point": "Quezon Ave", "toll_fee_php": 274, "vehicle_class": 1, "distance_km": 15.0},
        {"expressway": "skyway", "entry_point": "Buendia", "exit_point": "NLEX (End)", "toll_fee_php": 274, "vehicle_class": 1, "distance_km": 18.5},
        # TPLEX
        {"expressway": "tplex", "entry_point": "Rosario (Pangasinan)", "exit_point": "Tarlac City", "toll_fee_php": 167, "vehicle_class": 1, "distance_km": 50.0},
        {"expressway": "tplex", "entry_point": "Rosario (Pangasinan)", "exit_point": "Urdaneta", "toll_fee_php": 99, "vehicle_class": 1, "distance_km": 25.0},
        # SCTEX
        {"expressway": "sctex", "entry_point": "Dau (Angeles)", "exit_point": "Subic", "toll_fee_php": 176, "vehicle_class": 1, "distance_km": 55.0},
        {"expressway": "sctex", "entry_point": "Dau (Angeles)", "exit_point": "Clark", "toll_fee_php": 55, "vehicle_class": 1, "distance_km": 12.0},
        # CALAX
        {"expressway": "calax", "entry_point": "Mamplasan", "exit_point": "Laguna Blvd", "toll_fee_php": 80, "vehicle_class": 1, "distance_km": 10.0},
        {"expressway": "calax", "entry_point": "Mamplasan", "exit_point": "Sta. Rosa-Tagaytay Rd", "toll_fee_php": 120, "vehicle_class": 1, "distance_km": 18.0},
        # CAVITEX
        {"expressway": "cavitex", "entry_point": "Parañaque", "exit_point": "Kawit", "toll_fee_php": 108, "vehicle_class": 1, "distance_km": 14.0},
        # MCX
        {"expressway": "mcx", "entry_point": "SLEX (Susana Heights)", "exit_point": "Daang Hari", "toll_fee_php": 52, "vehicle_class": 1, "distance_km": 4.0},
        # NAIAX
        {"expressway": "naiax", "entry_point": "Skyway", "exit_point": "NAIA Terminal 3", "toll_fee_php": 57, "vehicle_class": 1, "distance_km": 5.0},
        # STAR Tollway
        {"expressway": "star_tollway", "entry_point": "Sto. Tomas", "exit_point": "Lipa", "toll_fee_php": 65, "vehicle_class": 1, "distance_km": 18.0},
        {"expressway": "star_tollway", "entry_point": "Sto. Tomas", "exit_point": "Batangas City", "toll_fee_php": 133, "vehicle_class": 1, "distance_km": 42.0},
    ]
}


def write_seed_data():
    """Write seed datasets to JSON files in the database directory."""
    fuel_path = DB_DIR / "fuel_prices.json"
    toll_path = DB_DIR / "toll_matrix.json"

    with open(fuel_path, "w") as f:
        json.dump(SEED_FUEL_PRICES, f, indent=2, default=str)
    print(f"✅ Wrote {len(SEED_FUEL_PRICES['prices'])} fuel price records → {fuel_path}")

    with open(toll_path, "w") as f:
        json.dump(SEED_TOLL_MATRIX, f, indent=2, default=str)
    print(f"✅ Wrote {len(SEED_TOLL_MATRIX['entries'])} toll entries → {toll_path}")


if __name__ == "__main__":
    write_seed_data()
