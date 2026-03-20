from fastapi import APIRouter, HTTPException

from app.models.request import QueryRequest
from app.models.response import QueryResponse
from app.services.rag import query_rag
from app.services.explainability import generate_explanation


router = APIRouter()


@router.post("/api/query", response_model=QueryResponse)
async def query_endpoint(request: QueryRequest):
    try:
        result = query_rag(
            query=request.query,
            collection_name=request.collection_name,
            top_k=request.top_k
        )
        
        explanation = None
        if result["sources"]:
            try:
                explanation = generate_explanation(
                    query=request.query,
                    answer=result["answer"],
                    sources=result["sources"]
                )
            except Exception as e:
                print(f"Explanation generation failed: {e}")
        
        return QueryResponse(
            answer=result["answer"],
            sources=result["sources"],
            explanation=explanation
        )
    except Exception as e:
        return QueryResponse(
            answer=f"Error processing query: {str(e)}",
            sources=[],
            explanation=None
        )
