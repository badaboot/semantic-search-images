import json
import sys
import weaviate
import weaviate.classes as wvc

# Ensure weaviate is running
# Run `docker compose up -d` in vector_db directory before executing this script
# weaviate ought be running on http://localhost:8080/v1

# Run remove_collection.py if ingest fails

client = weaviate.connect_to_local()

if not client.collections.exists("Image"):
    client.collections.create(
        "Image",
        vectorizer_config=wvc.config.Configure.Vectorizer.text2vec_ollama(
            # need this since weaviate is running in a container and Ollama is running on the host machine
            api_endpoint="http://host.docker.internal:11434",
            model="nomic-embed-text"
        )
    )

collection = client.collections.get("Image")

json_file = sys.argv[1] if len(sys.argv) > 1 else "descriptions_clean.json"

with open(json_file) as f:
    data = json.load(f)

for item in data:
    collection.data.insert({
        "filepath": item["filepath"],
        "description": item["description"]
    })
    print(f"Ingested: {item['filepath']}")

client.close()
print(f"Done. {len(data)} items ingested.")