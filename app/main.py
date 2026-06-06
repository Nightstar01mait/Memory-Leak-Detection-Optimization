from fastapi import FastAPI
from threading import Thread
from app.monitoring.memory_tracker import monitor_memory
from app.routes.leak_routes import router as leak_router

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Memory Optimization Backend Running"}

#Include router
app.include_router(leak_router)

# Start memory monitoring in background
monitor_thread = Thread(target=monitor_memory, daemon=True)
monitor_thread.start()