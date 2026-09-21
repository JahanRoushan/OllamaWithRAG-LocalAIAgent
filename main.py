from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever

model = OllamaLLM(model="llama3.2")

template = """
You are an assistant that answers questions about Amazon product reviews.

Use only the review information provided below to answer the question.
If the reviews do not contain enough information, say that the available reviews
are not sufficient to answer the question. Do not invent product details or
customer opinions.

Relevant reviews:
{reviews}

Question:
{question}
"""

prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

while True:
    print("\n\n-------------------------------")
    question = input("Ask a question about the Amazon reviews (q to quit): ")
    print("\n\n")
    if question.strip().lower() == "q":
        break

    reviews = retriever.invoke(question)
    result = chain.invoke({"reviews": reviews, "question": question})
    print(result)
