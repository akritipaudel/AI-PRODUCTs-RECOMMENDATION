from fastapi import APIRouter, Query
from app.services.vector_search import search_similar_items
from app.services.ai_description import generate_ai_description
import math

router = APIRouter()


def clean_result(item):
    """Ensure all numeric fields are safe for JSON serialization."""
    for k, v in item.items():
        if isinstance(v, float):
            if math.isnan(v) or math.isinf(v):
                item[k] = 0.0
        elif v is None:
            item[k] = ""
    return item


# Optional caching to prevent regenerating AI text for same product
_ai_cache = {}


@router.get("/recommend")
def recommend_items(query: str = Query(..., description="Enter your furniture search text")):
    """
    Given a furniture search term, returns product recommendations
    with AI-generated or locally-generated descriptions.
    """
    try:
        results = search_similar_items(query)
    except Exception as e:
        return {"error": f"Vector search failed: {e}"}

    clean_results = []

    for item in results:
        # Clean invalid JSON data
        item = clean_result(item)

        title = item.get("title", "Product")
        brand = item.get("brand", "Brand")
        category = item.get("category", "Furniture")

        # Use cache to avoid regenerating same text
        key = f"{title}-{brand}-{category}"
        if key in _ai_cache:
            item["ai_description"] = _ai_cache[key]
        else:
            try:
                desc = generate_ai_description(title, brand, category)
                _ai_cache[key] = desc
                item["ai_description"] = desc
            except Exception as e:
                item["ai_description"] = f"AI description unavailable. ({e})"

        clean_results.append(item)

    return {
        "query": query,
        "recommendations": clean_results,
        "total": len(clean_results),
    }
