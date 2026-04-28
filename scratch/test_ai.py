
import sys
from pathlib import Path
sys.path.append(str(Path("/Users/arronkianparejas/GoBot/gobot").absolute()))

from ai_engine.reasoning import GObotAI

def test_ai():
    ai = GObotAI()
    queries = [
        "Magkano from Pampanga to Baguio?",
        "Saan may murang gas?",
        "What is the best route to avoid traffic?",
        "Kailan ang sunod na toll increase?"
    ]
    
    print("--- GObot AI System Test ---")
    for q in queries:
        print(f"User: {q}")
        response = ai.generate_response(q)
        print(f"GObot: {response}")
        print("-" * 30)

if __name__ == "__main__":
    test_ai()
