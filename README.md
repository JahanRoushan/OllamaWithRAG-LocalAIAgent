# Local AI Agent with RAG - Simple Amazon Review CSV

This version uses a **small, simple CSV file included directly in the project**. There is no dataset download step.

## Dataset

The project includes `amazon_reviews.csv` with 100 Amazon-style product reviews. It is intentionally small so you can run the project locally without spending a long time downloading and embedding a large dataset.

Columns:

- `Product` - product name
- `Review` - customer review text
- `Rating` - rating from 1 to 5
- `Date` - review date
- `VerifiedPurchase` - Yes/No

> Note: these are sample Amazon-style reviews created for demonstrating the RAG pipeline; they are not copied from real Amazon customers.

## Setup

Install the packages:

```bash
pip install -r requirements.txt
```

Make sure Ollama is installed and running, then pull the models:

```bash
ollama pull llama3.2
ollama pull mxbai-embed-large
```

Run the application:

```bash
python main.py
```

On the first run, the CSV reviews are embedded and stored in `chroma_amazon_reviews_db/`.

## Example questions

- What do customers like about the products?
- What are the common complaints?
- Which products have battery-related feedback?
- What do customers say about product quality?
- What problems are mentioned repeatedly?
- Summarize the positive and negative feedback.

## Using your own CSV

You can replace `amazon_reviews.csv` with another CSV as long as it has these five columns:

```text
Product,Review,Rating,Date,VerifiedPurchase
```

After replacing the CSV, delete `chroma_amazon_reviews_db/` so the new reviews are embedded.
