import chromadb

# Create ChromaDB client
client = chromadb.Client()

# Create collection
collection = client.get_or_create_collection(
    name="python_functions"
)

# Add sample documents
collection.add(
    documents=[
        "Python functions are created using the def keyword.",
        "Functions help reuse code in Python.",
        "Python supports built-in and user-defined functions.",
        "A function can accept parameters and return values."
    ],
    ids=["1", "2", "3", "4"]
)


# Function to retrieve relevant chunks
def retrieve_chunks(query):

    results = collection.query(
        query_texts=[query],
        n_results=3
    )

    return results["documents"][0]