from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import time
import logging
from .routes import auth, fuel, toll, trip, gas_stations

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("gobot-api")

app = FastAPI(
    title="GObot API",
    version="1.0.0",
    description="Scalable Backend API for GObot Smart Pump Vehicle Roadtrip Assistant"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Performance Middleware (Target < 300ms)
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    
    # Log performance
    ms = process_time * 1000
    log_msg = f"Method: {request.method} Path: {request.url.path} Time: {ms:.2f}ms"
    if ms > 300:
        logger.warning(f"PERFORMANCE ALERT: {log_msg}")
    else:
        logger.info(log_msg)
        
    return response

@app.get("/")
async def root():
    return {
        "message": "Welcome to GObot API",
        "docs": "/docs",
        "status": "online"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "1.0.0", "timestamp": time.time()}

# Include Routers
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(fuel.router, prefix="/fuel", tags=["Fuel"])
app.include_router(toll.router, prefix="/toll", tags=["Toll"])
app.include_router(trip.router, prefix="/trip", tags=["Trip"])
app.include_router(gas_stations.router, prefix="/gas-stations", tags=["Gas Stations"])
