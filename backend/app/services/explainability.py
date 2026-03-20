from typing import List, Dict
import re
import numpy as np
from sentence_transformers import SentenceTransformer
from groq import Groq

from app.config import settings
from app.models.response import Source, Explanation, ConceptScore


# Initialize embedding model
embedding_model = SentenceTransformer(settings.embed_model)

# Initialize Groq client
client = Groq(api_key=settings.groq_api_key)


def extract_concepts(query: str, answer: str) -> List[str]:
    prompt = f"""Extract 3-5 key concepts or topics from this question and answer pair.
Return only the concepts, one per line.

Question: {query}
Answer: {answer}

Key concepts:"""
    
    try:
        response = client.chat.completions.create(
            model=settings.llm_model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=100
        )
        
        concepts_text = response.choices[0].message.content
        concepts = [line.strip().strip("-•*").strip() for line in concepts_text.split("\n") if line.strip()]
        return concepts[:5]
    except Exception:
        words = (query + " " + answer).split()
        return list(set([w for w in words if len(w) > 4]))[:5]


def compute_concept_scores(concepts: List[str], sources: List[Source]) -> List[ConceptScore]:
    concept_embeddings = embedding_model.encode(concepts)
    
    scores = []
    for i, concept in enumerate(concepts):
        concept_emb = np.array(concept_embeddings[i])
        
        source_scores = []
        for source in sources:
            source_emb = np.array(embedding_model.encode(source.text))
            
            cosine_sim = np.dot(concept_emb, source_emb) / (
                np.linalg.norm(concept_emb) * np.linalg.norm(source_emb)
            )
            source_scores.append(cosine_sim)
        
        avg_score = float(np.mean(source_scores)) if source_scores else 0.0
        scores.append(ConceptScore(concept=concept, score=avg_score))
    
    return sorted(scores, key=lambda x: x.score, reverse=True)


def highlight_sentences(answer: str, sources: List[Source]) -> List[str]:
    sentences = re.split(r'(?<=[.!?])\s+', answer)
    
    highlighted = []
    for sentence in sentences:
        if len(sentence.strip()) > 20:
            highlighted.append(sentence.strip())
    
    return highlighted[:3]


def generate_explanation(query: str, answer: str, sources: List[Source]) -> Explanation:
    concepts = extract_concepts(query, answer)
    concept_scores = compute_concept_scores(concepts, sources)
    highlighted = highlight_sentences(answer, sources)
    
    return Explanation(
        concepts=concept_scores,
        highlighted_sentences=highlighted
    )
