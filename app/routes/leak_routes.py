from fastapi import APIRouter

router = APIRouter()

# Global container causing memory leak
memory_leak_container = []

@router.get("/simulate-leak")
def simulate_memory_leak():

    # Allocate large memory block
    large_data = ["A" * 1_000_000 for _ in range(20)]

    # Store permanently in global list
    memory_leak_container.append(large_data)

    return {
        "message": "Memory leak simulated",
        "current_objects": len(memory_leak_container)
    }