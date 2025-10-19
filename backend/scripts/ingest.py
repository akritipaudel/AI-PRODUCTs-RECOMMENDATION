# backend/scripts/ingest.py
# -------------------------------------------------------------
# PURPOSE:
#   Converts cleaned furniture product data into embeddings
#   and builds a FAISS index for fast vector-based recommendations.
#
# INPUT  : backend/data/products_cleaned.csv
# OUTPUT : backend/data/vectors_multimodal.npy
#          backend/data/faiss_index_multimodal.bin
# -------------------------------------------------------------

import os
import pandas as pd
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

# -------------------------------------------------------------
# 1️⃣ Setup paths
# -------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "../data/products_cleaned.csv")
VEC_PATH = os.path.join(BASE_DIR, "../data/vectors_multimodal.npy")
INDEX_PATH = os.path.join(BASE_DIR, "../data/faiss_index_multimodal.bin")

os.makedirs(os.path.join(BASE_DIR, "../data"), exist_ok=True)

# -------------------------------------------------------------
# 2️⃣ Load dataset
# -------------------------------------------------------------
print("📂 Loading dataset...")
df = pd.read_csv(DATA_PATH)

if "text_for_embedding" not in df.columns:
    raise ValueError("❌ Missing 'text_for_embedding' column in CSV!")

df.dropna(subset=["text_for_embedding"], inplace=True)
print(f"✅ Loaded {len(df)} valid rows for embedding")

# -------------------------------------------------------------
# 3️⃣ Load embedding model
# -------------------------------------------------------------
model_name = "sentence-transformers/all-MiniLM-L6-v2"
print(f"🧠 Loading embedding model: {model_name}")
model = SentenceTransformer(model_name)

# -------------------------------------------------------------
# 4️⃣ Generate text embeddings
# -------------------------------------------------------------
print("⚙️ Generating text embeddings (this may take a few minutes)...")

embeddings = model.encode(
    df["text_for_embedding"].tolist(),
    show_progress_bar=True,
    normalize_embeddings=True  # cosine similarity-safe
)

# Check for invalid embeddings
if np.any(np.isnan(embeddings)):
    print("⚠️ Detected NaNs in embeddings, replacing with zeros...")
    embeddings = np.nan_to_num(embeddings)

np.save(VEC_PATH, embeddings)
print(f"💾 Saved embeddings → {VEC_PATH}")

# -------------------------------------------------------------
# 5️⃣ Build FAISS index
# -------------------------------------------------------------
dimension = embeddings.shape[1]
index = faiss.IndexFlatIP(dimension)  # inner product = cosine sim for normalized vectors
index.add(embeddings)

faiss.write_index(index, INDEX_PATH)
print(f"✅ FAISS index saved → {INDEX_PATH}")
print("Total vectors indexed:", index.ntotal)

# -------------------------------------------------------------
# 6️⃣ Done
# -------------------------------------------------------------
print("🎯 Ingestion complete! Your search system is ready.")
