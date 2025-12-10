"""
Part I: Deploying a Local Model with Ollama
"""

from ollama import chat
import json
from datetime import datetime

# Model selection
model_name = 'smollm2:1.7b'

print(f"Testing model: {model_name}\n")

# Test basic query to verify model deployment
response = chat(model=model_name, messages=[
    {'role': 'user', 'content': 'Why is the sky blue?'}
])

print("Query: Why is the sky blue?")
print(f"Response: {response.message.content}\n")

# Save observations to JSON
observations = {
    "model": model_name,
    "timestamp": datetime.now().isoformat(),
    "query": "Why is the sky blue?",
    "response": response.message.content,
    "observations": "Model responds correctly to basic queries"
}

with open(f'observations_part1_{model_name.replace(":", "_")}.json', 'w') as f:
    json.dump(observations, f, indent=2)

print("✓ Observations saved to JSON")
