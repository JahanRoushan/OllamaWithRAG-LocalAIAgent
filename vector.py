from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
import os
import pandas as pd

# Simple CSV dataset bundled with the project.
DATA_FILE = "amazon_reviews.csv"
DB_LOCATION = "./chroma_amazon_reviews_db"
COLLECTION_NAME = "amazon_product_reviews"

if not os.path.exists(DATA_FILE):
    raise FileNotFoundError(f"{DATA_FILE} was not found in the project folder.")

df = pd.read_csv(DATA_FILE)
required_columns = {"Product", "Review", "Rating", "Date", "VerifiedPurchase"}
missing = required_columns - set(df.columns)
if missing:
    raise ValueError(f"Missing required columns in {DATA_FILE}: {sorted(missing)}")

embeddings = OllamaEmbeddings(model="mxbai-embed-large")
index_marker = os.path.join(DB_LOCATION, ".indexed")
add_documents = not os.path.exists(index_marker)

vector_store = Chroma(
    collection_name=COLLECTION_NAME,
    persist_directory=DB_LOCATION,
    embedding_function=embeddings,
)

if add_documents:
    documents = []
    ids = []

    for i, row in df.iterrows():
        review = str(row["Review"]).strip()
        product = str(row["Product"]).strip()
        if not review or review.lower() == "nan":
            continue

        documents.append(
            Document(
                page_content=f"Product: {product}\nReview: {review}",
                metadata={
                    "product": product,
                    "rating": float(row["Rating"]),
                    "date": str(row["Date"]),
                    "verified_purchase": str(row["VerifiedPurchase"]),
                },
            )
        )
        ids.append(str(i))

    if documents:
        vector_store.add_documents(documents=documents, ids=ids)
        os.makedirs(DB_LOCATION, exist_ok=True)
        with open(index_marker, "w", encoding="utf-8") as f:
            f.write(f"Indexed {len(documents)} reviews.\n")

retriever = vector_store.as_retriever(search_kwargs={"k": 5})
