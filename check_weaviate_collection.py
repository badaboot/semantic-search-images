import weaviate
from weaviate.classes.query import MetadataQuery

client = weaviate.connect_to_local()
collection = client.collections.get("Image")

result = collection.aggregate.over_all(total_count=True)
print(f"Total objects: {result.total_count}")


client = weaviate.connect_to_local()
collection = client.collections.get("Image")

results = collection.query.near_text(
    query="cat",
    limit=3,
    # certainty: 0 to 1, higher = stricter matching
    return_metadata=MetadataQuery(distance=True, certainty=True, score=True)
)

for obj in results.objects:
    print("filepath:", obj.properties["filepath"])
    print("distance:", obj.metadata.distance)
    print("certainty:", obj.metadata.certainty)
    print("score:", obj.metadata.score)
    print("---")

client.close()
