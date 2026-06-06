import gc
from app.routes.leak_routes import memory_leak_container

MEMORY_THRESHOLD =70 # MB

def cleanup_memory(current_memory):

    if current_memory > MEMORY_THRESHOLD:

        print("\n⚠ High memory usage detected")
        print("🧹 Starting cleanup process...")

        # Clear leaked objects
        memory_leak_container.clear()

        # Force garbage collection
        gc.collect()

        print("✅ Memory cleanup completed\n")