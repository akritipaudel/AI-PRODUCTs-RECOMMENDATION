# backend/app/services/vector_search.py
import os
import numpy as np
import pandas as pd
import faiss
from sentence_transformers import SentenceTransformer
from PIL import Image
from dotenv import load_dotenv
import traceback

load_dotenv()

DATA_PATH = "data/products_cleaned.csv"
INDEX_PATH = "data/faiss_index_multimodal.bin"
VEC_PATH = "data/vectors_multimodal.npy"

# --- Load FAISS index and models ---
try:
    print("🔹 Loading cleaned data, FAISS index, and multimodal models...")
    df = pd.read_csv(DATA_PATH)
    index = faiss.read_index(INDEX_PATH)
    vectors = np.load(VEC_PATH)
    text_model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    img_model = SentenceTransformer("clip-ViT-B-32")
    print(f"✅ Vector search service initialized successfully! Mode: Multimodal (Index dim = {index.d})")

except Exception as e:
    print("❌ Initialization failed:", e)
    df, index, text_model, img_model = None, None, None, None

# --- Main search ---
def search_similar_items(query: str, top_k: int = 6):
    global df, index, text_model, img_model

    try:
        if index is None or text_model is None:
            raise ValueError("Vector search not initialized properly.")

        # Encode query text
        text_vec = text_model.encode([query], normalize_embeddings=True)
        text_dim = text_vec.shape[1]

        # Compute expected total dim
        expected_dim = index.d
        img_dim = expected_dim - text_dim

        # Build dummy image vector (zeros to match FAISS dim)
        img_vec = np.zeros((1, img_dim))

        # Combine into one multimodal vector
        query_vec = np.hstack((text_vec, img_vec)).astype("float32")

        assert query_vec.shape[1] == expected_dim, \
            f"Query dim {query_vec.shape[1]} ≠ FAISS index dim {expected_dim}"

        # Perform FAISS search
        scores, ids = index.search(query_vec, top_k)

        # Return top matches
        results = []
        for i, idx in enumerate(ids[0]):
            if idx < len(df):
                item = df.iloc[idx].to_dict()
                item["score"] = float(scores[0][i])
                if isinstance(item.get("images"), str):
                    try:
                        item["images"] = eval(item["images"])
                    except:
                        item["images"] = []
                results.append(item)

        return results

    except Exception:
        print("⚠️ Vector search failed:\n", traceback.format_exc())
        return []
