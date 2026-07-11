from llm.groq_client import ask_llm
from vector_db.search import search_news


def build_context(results):
    context = ""

    for item in results:
        payload = item.payload

        context += f"""
Title: {payload['title']}
Description: {payload['description']}
Source: {payload['source']}

"""

    return context


def ask_financial_assistant(question):

    # Search relevant news
    results = search_news(question)

    # Build context
    context = build_context(results)

    # Create prompt
    prompt = f"""
You are a professional financial AI assistant.

Use ONLY the information provided in the context.

If the answer is not present in the context, clearly say:
"I couldn't find relevant information in the retrieved financial news."

Do not make up facts.

Context:
{context}

Question:
{question}

Answer:
"""

    # Call Groq LLM
    answer = ask_llm(prompt)

    # Return response
    return answer