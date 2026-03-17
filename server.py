from fastapi import FastAPI, Body
from contextlib import asynccontextmanager
from fastapi.responses import HTMLResponse
import weaviate
import os
from fastapi.staticfiles import StaticFiles
from weaviate.classes.query import MetadataQuery


client = None
static_dir = os.path.abspath("static")

@asynccontextmanager
async def lifespan(app: FastAPI):
    global client
    client = weaviate.connect_to_local()
    print("Connected to Weaviate")
    yield
    client.close()
    print("Disconnected from Weaviate")

app = FastAPI(lifespan=lifespan)
# Mount the static directory to the "/static" URL path
app.mount("/static", StaticFiles(directory=static_dir), name="static")

@app.get("/", response_class=HTMLResponse)
async def read_index():
    with open(os.path.join(static_dir, "index.html")) as f:
        return HTMLResponse(content=f.read(), status_code=200)
    
@app.get("/image")
def get_image(path: str):
    from fastapi.responses import FileResponse
    return FileResponse(path)

@app.patch("/update/{uuid}")
def update_description(uuid: str, payload: dict = Body(...)):
    collection = client.collections.get("Image")
    collection.data.update(
        uuid=uuid,
        properties={"description": payload["description"]}
    )
    return {"status": "ok"}

@app.get("/search")
def search(q: str):
    collection = client.collections.get("Image")
    results = collection.query.near_text(
        query=q,
        limit=10,
        certainty=0.8,
         return_metadata=MetadataQuery(distance=True, certainty=True)
    )
    return [
        {
            "uuid": str(obj.uuid),
            "filepath": obj.properties["filepath"],
            "description": obj.properties["description"],
            # certainty: 0 to 1, higher = stricter matching
            "certainty": obj.metadata.certainty
        }
        for obj in results.objects
    ]

