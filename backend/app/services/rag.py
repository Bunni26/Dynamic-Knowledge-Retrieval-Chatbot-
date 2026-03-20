from typing import List, Dict
from sentence_transformers import SentenceTransformer
from groq import Groq

from app.config import settings
from app.db.chroma_client import chroma_client
from app.models.response import Source


# Initialize embedding model
embedding_model = SentenceTransformer(settings.embed_model)

# Initialize Groq client
client = Groq(api_key=settings.groq_api_key)


def embed_query(query: str) -> List[float]:
    embedding = embedding_model.encode(query)
    return embedding.tolist()


def retrieve_chunks(query: str, collection_name: str = "default", top_k: int = 4) -> List[Source]:
    collection = chroma_client.get_collection(collection_name)
    
    if collection is None:
        return []
    
    query_embedding = embed_query(query)
    
    effective_top_k = top_k or settings.top_k

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=effective_top_k
    )
    
    sources = []
    seen_texts = set()
    
    if results["ids"] and len(results["ids"]) > 0:
        for i in range(len(results["ids"][0])):
            text = results["documents"][0][i]
            if text not in seen_texts:
                seen_texts.add(text)
                sources.append(Source(
                    chunk_id=results["ids"][0][i],
                    text=text,
                    score=1.0 - results["distances"][0][i],
                    metadata=results["metadatas"][0][i] if results["metadatas"] else {}
                ))
    
    return sources


def build_prompt(query: str, sources: List[Source]) -> str:
    context = "\n\n".join([source.text for source in sources]).strip()

    return f"""You are a strict Retrieval-Augmented Generation (RAG) assistant.

NON-NEGOTIABLE RULES:
- Answer ONLY using the provided CONTEXT.
- Do NOT use prior knowledge.
- Do NOT guess or assume anything.
- If the CONTEXT is empty or insufficient, respond EXACTLY:
  "I don't have enough information from the document to answer this question."
- If the QUESTION is not related to the CONTEXT, respond EXACTLY:
  "The question is not related to the provided document."
- Do NOT hallucinate.

ANSWER QUALITY RULES:
- Provide a COMPLETE answer, not just a single word.
- If the answer is short (like "DevOps"), expand it using the CONTEXT.
- Use clear formatting:
  - One-line direct answer
  - Then supporting details from context (if available)

OUTPUT FORMAT:

Answer: <direct answer>

Supporting Evidence:
- <relevant point from context>
- <relevant point from context>

---------------------
CONTEXT:
{context}
---------------------

QUESTION:
{query}
---------------------

FINAL ANSWER:"""


def generate_answer(prompt: str) -> str:
    try:
        response = client.chat.completions.create(
            model=settings.llm_model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1024
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error generating answer: {str(e)}"


def query_rag(query: str, collection_name: str = "default", top_k: int = 4) -> Dict:
    try:
        sources = retrieve_chunks(query, collection_name, top_k)
        
        if not sources:
            return {
                "answer": "I don't have enough information from the document to answer this question.",
                "sources": []
            }
        
        prompt = build_prompt(query, sources)
        answer = generate_answer(prompt)
        
        return {
            "answer": answer,
            "sources": sources
        }
    except Exception as e:
        return {
            "answer": f"Error processing query: {str(e)}",
            "sources": []
        }
