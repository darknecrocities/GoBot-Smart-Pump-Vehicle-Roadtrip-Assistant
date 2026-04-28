"""
GObot Data Pipeline — Orchestrates all scrapers and normalizes output.
"""
import json
from datetime import datetime
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from scrapers.fuel_scraper import FuelScraper
from scrapers.toll_scraper import TollScraper
from database.seed_data import write_seed_data

DB_DIR = Path(__file__).parent.parent / "database"


class DataPipeline:
    def __init__(self):
        self.fuel_scraper = FuelScraper()
        self.toll_scraper = TollScraper()
        self.results = {}

    def run(self):
        print("=" * 50)
        print("🔄 GObot Data Pipeline — Starting")
        print("=" * 50)

        # Step 1: Ensure seed data exists
        write_seed_data()

        # Step 2: Scrape fuel prices
        print("\n📊 Phase 1: Fuel Prices")
        fuel_data = self.fuel_scraper.scrape_prices()
        if fuel_data:
            self._save("fuel_prices.json", fuel_data)
            self.results["fuel"] = {"status": "ok", "records": len(fuel_data.get("prices", []))}
        else:
            self.results["fuel"] = {"status": "fallback_seed"}

        # Step 3: Scrape toll fees
        print("\n🛣️  Phase 2: Toll Fees")
        toll_data = self.toll_scraper.scrape_all()
        if toll_data:
            self.toll_scraper.save(toll_data)
            self.results["toll"] = {"status": "ok", "records": len(toll_data.get("entries", []))}
        else:
            self.results["toll"] = {"status": "fallback_seed"}

        # Step 4: Summary
        print("\n" + "=" * 50)
        print("✅ Pipeline Complete")
        print(json.dumps(self.results, indent=2))
        print("=" * 50)
        return self.results

    def _save(self, filename, data):
        path = DB_DIR / filename
        with open(path, "w") as f:
            json.dump(data, f, indent=2, default=str)
        print(f"  💾 Saved → {path}")


if __name__ == "__main__":
    pipeline = DataPipeline()
    pipeline.run()
