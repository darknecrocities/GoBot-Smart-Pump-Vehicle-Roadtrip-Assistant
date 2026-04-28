import asyncio
from langgraph.workflow import app

async def run_aaes_loop():
    print("🚀 GObot Autonomous Antigravity Engineering System (AAES) Starting...")
    
    # Initial State
    initial_state = {
        "modules": {},
        "scores": {},
        "history": [],
        "iteration": 1,
        "quality_threshold": 9.5
    }
    
    # Run the workflow
    final_state = await app.ainvoke(initial_state)
    
    print("\n--- FINAL SYSTEM STATUS ---")
    print(f"Final Iteration: {final_state['iteration']}")
    print(f"Average Quality Score: {sum(final_state['scores'].values()) / len(final_state['scores'])}")
    print(f"Modules Built: {list(final_state['modules'].keys())}")
    print("---------------------------")
    print("System Ready for Production Deployment.")

if __name__ == "__main__":
    asyncio.run(run_aaes_loop())
