import sys
import os
from pathlib import Path

# Add project root to path
sys.path.append(str(Path(__file__).parent.parent))

from rag.agentic_rag_us_stock import detect_entities_in_query, retriever

# Test 1: Entity detection
query = "What is NVIDIA's revenue forecast for 2026?"
detected = detect_entities_in_query(query)
print(f"Detected entities: {detected}")

# Test 2: Retrieval (mocking vs for now if needed, but let's try real if env is set)
# We can't easily run it without a real DB and valid embeddings, but we can verify the logic flow.

print("Test script finished.")
