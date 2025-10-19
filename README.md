# AI Furniture Recommendation Web App

This project is an **AI-powered furniture recommendation system** that suggests products and analyzes furniture data.  
It combines **Machine Learning**, **Natural Language Processing**, and **Generative AI** with a full-stack setup using **FastAPI** (backend) and **React** (frontend).

The app can recommend products based on text prompts, generate creative descriptions using AI, and show analytics such as popular brands, price trends, and category distributions.

---

## What This Project Does

- **Smart Product Search** – Enter a query like “wooden chair” or “metal table,” and the model finds the most similar products.  
- **AI Descriptions** – Uses a lightweight GenAI model (LangChain + OpenAI or local) to generate short creative descriptions for products.  
-  **Analytics Dashboard** – A separate page that visualizes price ranges, top brands, and category insights.  
-  **Hybrid Recommendation Engine** – Combines semantic text similarity with price similarity for better results.  
-  **End-to-End System** – Works seamlessly with React frontend and FastAPI backend.

---

##  Tech Stack Overview

| Component | Technology Used |
|------------|----------------|
| **Frontend** | React, TailwindCSS, Axios |
| **Backend** | FastAPI, Uvicorn |
| **Machine Learning / NLP** | Sentence Transformers (`all-MiniLM-L6-v2`), scikit-learn |
| **Vector Database** | FAISS (or Pinecone if preferred) |
| **Generative AI** | LangChain + OpenAI / Local LLM |
| **Visualization** | Matplotlib, Seaborn, Plotly |

---

##  How It Works (In Simple Terms)

1. The dataset (with furniture product details) is cleaned and preprocessed in Jupyter notebooks.  
2. Each product’s text (title, brand, description, etc.) is converted into **embeddings** using Sentence Transformers.  
3. The embeddings are stored in a **vector database** (FAISS).  
4. When a user enters a search query, it’s converted into an embedding, and the system finds the most similar items.  
5. A **hybrid score** (based on both text similarity and price difference) determines the best recommendations.  
6. Optionally, a **Generative AI model** creates a short creative description for each result.  
7. The frontend displays the products beautifully with images, prices, and similarity scores.  
8. A separate analytics page shows data insights using charts.

---

##  How to Run the Project

###  1. Clone or Download
Clone this repository or download it as a ZIP and open it in VS Code.

---

### 🖥️ 2. Setup and Run the Backend
```bash
cd backend
python -m venv .venv
.\.venv\Scripts\activate 


pip install -r requirements.txt
python -m uvicorn app.main:app --reload
