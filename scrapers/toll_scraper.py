"""
GObot Toll Fee Scraper — Philippine expressway toll data collector.
"""
import requests
from bs4 import BeautifulSoup
import json, re
from datetime import datetime
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))
from database.seed_data import SEED_TOLL_MATRIX


class TollScraper:
    SOURCES = [
        {"name": "NLEX", "url": "https://www.nlex.com.ph/toll-rates"},
        {"name": "SMC Infra", "url": "https://www.smcinfra.com/toll-rates"},
    ]

    def __init__(self):
        self.headers = {"User-Agent": "Mozilla/5.0"}
        self.data = []

    def scrape_all(self) -> dict:
        print("Starting toll scraper...")
        for src in self.SOURCES:
            try:
                resp = requests.get(src["url"], headers=self.headers, timeout=15)
                resp.raise_for_status()
                soup = BeautifulSoup(resp.text, "html.parser")
                for table in soup.find_all("table"):
                    for row in table.find_all("tr")[1:]:
                        cols = [td.get_text(strip=True) for td in row.find_all("td")]
                        if len(cols) >= 3:
                            nums = re.findall(r"[\d.]+", cols[2].replace(",",""))
                            self.data.append({
                                "expressway": src["name"].lower(),
                                "entry_point": cols[0],
                                "exit_point": cols[1],
                                "toll_fee_php": float(nums[0]) if nums else 0,
                                "vehicle_class": 1,
                            })
            except Exception as e:
                print(f"  Warning: {src['name']} failed — {e}")

        if not self.data:
            print("  Using seed toll data")
            return SEED_TOLL_MATRIX

        return {"last_updated": datetime.now().isoformat(), "source": "live", "entries": self.data}

    def save(self, data, path=None):
        path = path or Path(__file__).parent.parent / "database" / "toll_matrix.json"
        with open(path, "w") as f:
            json.dump(data, f, indent=2, default=str)

if __name__ == "__main__":
    s = TollScraper()
    d = s.scrape_all()
    s.save(d)
    print(json.dumps(d, indent=2, default=str)[:500])
