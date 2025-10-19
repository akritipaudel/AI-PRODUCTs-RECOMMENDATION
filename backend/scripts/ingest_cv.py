# backend/scripts/ingest_cv.py
# -------------------------------------------------------------
# PURPOSE:
#   Builds a *multimodal* FAISS index using both text and image
#   embeddings for better furniture recommendations.
#
# INPUT  : backend/data/products_cleaned.csv
# OUTPUT : backend/data/vectors_multimodal.npy
#          backend/data/faiss_index_multimodal.bin
# -------------------------------------------------------------

import os
import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
from PIL import Image
import requests
from io import BytesIO
import faiss
from tqdm import tqdm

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
print(f"✅ Loaded {len(df)} rows")

# Convert stringified lists into Python lists
def safe_eval_images(x):
    if isinstance(x, str):
        try:
            val = eval(x)
            return val if isinstance(val, list) else [val]
        except Exception:
            return [x]
    return [x]

df["images"] = df["images"].apply(safe_eval_images)

# -------------------------------------------------------------
# 3️⃣ Load models
# -------------------------------------------------------------
print("🧠 Loading models...")
text_model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
img_model = SentenceTransformer("clip-ViT-B-32")

# -------------------------------------------------------------
# 4️⃣ Generate text embeddings
# -------------------------------------------------------------
print("✍️ Generating text embeddings...")
text_embeddings = text_model.encode(
    df["title"].astype(str).tolist(),
    show_progress_bar=True,
    normalize_embeddings=True
)

# -------------------------------------------------------------
# 5️⃣ Generate image embeddings (with robust error handling)
# -------------------------------------------------------------
def encode_image_safe(url):
    try:
        image = Image.open(BytesIO(requests.get(url, timeout=5).content)).convert("RGB")
        emb = img_model.encode(image, normalize_embeddings=True)
        return emb
    except Exception:
        # 512 = CLIP ViT-B-32 embedding size
        return np.zeros((512,), dtype=np.float32)

print("🖼️ Generating image embeddings...")
image_embeddings = []
for urls in tqdm(df["images"].tolist(), desc="Encoding images"):
    image_embeddings.append(encode_image_safe(urls[0]))  # use the first image per product

image_embeddings = np.vstack(image_embeddings)

# -------------------------------------------------------------
# 6️⃣ Combine text + image embeddings
# -------------------------------------------------------------
print("🔗 Combining text + image embeddings...")
embeddings = np.hstack((text_embeddings, image_embeddings))

# Normalize combined embeddings for cosine similarity
embeddings = embeddings / np.linalg.norm(embeddings, axis=1, keepdims=True)

# -------------------------------------------------------------
# 7️⃣ Save embeddings & FAISS index
# -------------------------------------------------------------
np.save(VEC_PATH, embeddings)
print(f"💾 Saved embeddings → {VEC_PATH}")

dimension = embeddings.shape[1]
index = faiss.IndexFlatIP(dimension)  # inner product = cosine similarity (normalized)
index.add(embeddings)
faiss.write_index(index, INDEX_PATH)

print(f"✅ Multimodal FAISS index created → {INDEX_PATH}")
print("Total vectors indexed:", index.ntotal)
print("🎯 Ingestion complete!")
