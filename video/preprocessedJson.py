import requests
import os
import json
import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import joblib

# -----------------------------------------------------
# Function: Create Embedding using local Ollama server
# -----------------------------------------------------
def create_embedding(text_list):
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",    # Make sure this model is pulled in Ollama
        "input": text_list
    })
    r.raise_for_status()
    return r.json()["embeddings"]

# -----------------------------------------------------
# Step 1: Load all JSON files and generate embeddings
# -----------------------------------------------------
json_folder = "jsons"   # Folder containing your Basic.json, Heading.json, etc.
my_dicts = []
chunk_id = 0

for json_file in os.listdir(json_folder):
    if not json_file.endswith(".json"):
        continue

    path = os.path.join(json_folder, json_file)
    with open(path, "r", encoding="utf-8") as f:
        content = json.load(f)

    print(f"Creating Embeddings for {json_file}")

    # Get text from chunks
    texts = [c["text"] for c in content["chunks"]]
    embeddings = create_embedding(texts)

    # Merge embeddings back into each chunk
    for i, chunk in enumerate(content["chunks"]):
        chunk["chunk_id"] = chunk_id
        chunk["embedding"] = embeddings[i]
        chunk_id += 1
        my_dicts.append(chunk)

# -----------------------------------------------------
# Step 2: Create DataFrame from all chunks
# -----------------------------------------------------
df = pd.DataFrame.from_records(my_dicts)
print(f"\n✅ Total Chunks Embedded: {len(df)}")
print(df.head(3))  # Optional preview
joblib.dump(df, 'embeddings.joblib')

# -----------------------------------------------------
# Step 3: Take user query and find top matches
# -----------------------------------------------------

