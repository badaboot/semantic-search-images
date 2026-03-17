# Semantic search with images

Blog post with demo and architecture diagram https://aiturtle.substack.com/p/semantic-search-with-images-using

Steps

1. Run Weaviate and ollama locally. Weaviate is needed to run the app, ollama is for caption generation, and requires gemma model (can change in `generate_caption.py`)
2. Create image captions with `python3 loop_images.sh PATH_TO_IMAGE_DIR`. This adds to `descriptions.json`
3. Run `ingest.py` for Weaviate to ingest the json file. Can check with `check_weaviate_collection.py` and remove collection with `remove_collection.py`
4. Run server: `uvicorn server:app --reload` and go to `http://localhost:8000/` to see search in action

NOTE:

- `descriptions.json` is a generated file
- `IMAGE_DIR` is not provided. It's a folder that's full of images to search through

### Troubleshooting

Ensure ollama text embed works with the expected model

```
curl -X POST http://localhost:11434/api/embed \
  -H "Content-Type: application/json" \
  -d '{
    "model": "nomic-embed-text",
    "input": [
      "First sentence",
      "Second sentence",
      "Third sentence"
    ]
  }'
```
