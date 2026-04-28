# 🚀 GObot: Smart Pump Vehicle Roadtrip Assistant

GObot is an advanced, offline-first roadtrip assistant designed for Filipino travelers. It helps users optimize fuel consumption, calculate toll fees, and plan efficient routes across the Philippines using a combination of real-time data scraping and local AI reasoning.

## ✨ Features

- **🛣️ Intelligent Trip Planning**: Optimized routing using OpenStreetMap and OSRM.
- **⛽ Fuel Optimizer**: Real-time fuel price tracking and consumption estimates.
- **🛣️ Toll Calculator**: Accurate toll fee calculations for NLEX, SLEX, Skyway, and more.
- **🤖 Local AI Reasoning**: Powered by a local LLM (Mistral) for Taglish-capable roadtrip advice.
- **📶 Offline-First Design**: Built with Flutter for seamless use even in remote areas.
- **🔄 Autonomous Engineering**: Continuous self-improvement loop using AAES (Autonomous Antigravity Engineering System).

## 🛠️ Tech Stack

- **Frontend**: Flutter (Riverpod, Glassmorphism UI, Flutter Animate)
- **Backend**: FastAPI (Python 3.13)
- **AI Engine**: LangChain/CrewAI, FAISS (Vector DB), Local GGUF Inference
- **Database**: Firebase Firestore (Sync), Local Persistence
- **Infrastructure**: Cloud Run (Deployment)

## 🚀 Getting Started

### Prerequisites

- Python 3.13+
- Flutter SDK
- Firebase Account

### Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd gobot
   ```

2. **Setup Backend**:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r ../requirements.txt
   ```

3. **Configure Environment**:
   - Copy `.env.example` to `.env`:
     ```bash
     cp .env.example .env
     ```
   - Fill in your API keys and configuration in `.env`.

4. **Setup AI Models**:
   - Place your Mistral GGUF model in `ai_engine/models/`.
   - Ensure the path in `.env` matches the model filename.

5. **Run the App**:
   - Start Backend:
     ```bash
     uvicorn backend.main:app --reload
     ```
   - Run Flutter App:
     ```bash
     cd flutter_app
     flutter run
     ```

## 🏗️ Project Structure

```text
gobot/
├── ai_engine/          # RAG and LLM reasoning logic
├── backend/            # FastAPI source code
│   ├── routes/         # API Endpoints
│   ├── services/       # Business logic
│   └── database/       # Firebase & local DB setup
├── crewai_system/      # Multi-agent orchestration
├── database/           # Local data & seed files
├── flutter_app/        # Mobile application source
├── langgraph/          # AAES workflow definitions
├── scrapers/           # Fuel and Toll data collectors
└── .env                # Environment variables (ignored)
```

## ⚖️ License

Distributed under the MIT License. See `LICENSE` for more information.

---
Built with 💙 for the Filipino Roadtripper.
