import weaviate

client = weaviate.connect_to_local()
collection = client.collections.get("Image")

result = collection.aggregate.over_all(total_count=True)
print(f"Total objects: {result.total_count}")

client.close()
