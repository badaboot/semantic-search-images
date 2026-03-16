# semantic search with images

Run server: `uvicorn server:app --reload`

NOTE:

- `description.json` is a generated file
- `images_for_llm/` is not provided. It's a folder that's full of images to search through

TODO:

- after run `loop_images.sh`, verify the output `description.json` is valid. Can do so with `python -c "import json; data=json.load(open('descriptions_clean.json')); print(len(data), 'entries')"` should output something like `56 entries`
- Run `check_weaviate_collection.py` to ensure text embeddings are imported correctly
- Remove collection by `python3 remove_collection.py`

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
