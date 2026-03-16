import weaviate
client = weaviate.connect_to_local()
client.collections.delete("Image")
client.close()
print("Deleted")
