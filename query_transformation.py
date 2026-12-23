
from ollama import chat, ChatResponse
from config import CHAT_MODEL

system_prompt1 = """
You are a query expansion assistant.
Expand the user's query with relevant synonyms, abbreviations,
and technical terminology to improve semantic search.

Preserve the original meaning.
Return only the expanded query.
"""

system_prompt2 = """
You are a query rewriting assistant.
Rewrite the user's query to make it clearer and more suitable
for semantic search.

Preserve the original intent.
Return only the rewritten query.
"""

system_prompt3 = """
You are a multi-query generation assistant.
Generate exactly 3 alternative search queries based on
the user's original query.

Each query should explore a different phrasing or aspect
while preserving the original intent.

Return only the 3 queries, one per line.
"""

def expand_query(query):
    response: ChatResponse = chat(
        model=CHAT_MODEL,
        messages=[
            {"role": "system", "content": system_prompt1},
            {"role": "user", "content": query},
        ],
    )
    return response.message.content.strip()

def rewrite_query(query):
    response: ChatResponse = chat(
        model=CHAT_MODEL,
        messages=[
            {"role": "system", "content": system_prompt2},
            {"role": "user", "content": query},
        ],
    )
    return response.message.content.strip()

def generate_multi_queries(query):
    response: ChatResponse = chat(
        model=CHAT_MODEL,
        messages=[
            {"role": "system", "content": system_prompt3},
            {"role": "user", "content": query},
        ],
    )
    return response.message.content.strip().splitlines()

def transform(query):
    expanded = expand_query(query)
    rewritten = rewrite_query(expanded)
    queries = generate_multi_queries(rewritten)
    return queries
