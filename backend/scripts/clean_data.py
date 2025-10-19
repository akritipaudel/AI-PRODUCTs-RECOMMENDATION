# clean_data.py
import pandas as pd
import numpy as np
import re
import ast
import os


# Load dataset

os.makedirs("backend/data", exist_ok=True)

# Read the raw CSV converted from Excel earlier.
df = pd.read_csv("data/products.csv")
print("Original shape:", df.shape)


# Handle missing values

# These columns hold text — we replace NaN with blank strings.
text_cols = ['title', 'brand', 'description', 'categories', 'material', 'color']
for col in text_cols:
    df[col] = df[col].fillna("").astype(str).str.strip()

# Manufacturer & country — if empty, mark as "Unknown"
df['manufacturer'] = df['manufacturer'].fillna("Unknown")
df['country_of_origin'] = df['country_of_origin'].fillna("Unknown")

# Handle missing prices
#   Convert price column to numeric (invalid text → NaN)
df['price'] = pd.to_numeric(df['price'], errors='coerce')

#   Try to fill missing prices using mean within each category.
#   If still empty, fill with overall mean.
df['price'] = df.groupby('categories')['price'].transform(
    lambda x: x.fillna(x.mean())
)
df['price'] = df['price'].fillna(df['price'].mean())


#Clean text content
# Function to remove unwanted symbols, URLs, and extra spaces.
def clean_text(text):
    text = re.sub(r'http\S+|www\S+', '', str(text))      # remove links
    text = re.sub(r'[^A-Za-z0-9(),.!?\s\'"-]', ' ', text)  # keep readable chars
    text = re.sub(r'\s+', ' ', text).strip()             # collapse multiple spaces
    return text


for col in ['title', 'description', 'brand', 'categories', 'material', 'color']:
    df[col] = df[col].apply(clean_text)


#  Parse list-like columns
# Some columns (like categories/images) look like "['Chair','Wood']".
# We’ll convert them to plain strings like "Chair|Wood".
def parse_list_column(x):
    try:
        val = ast.literal_eval(x)
        if isinstance(val, list):
            return '|'.join(map(str, val))
        return str(x)
    except Exception:
        return str(x)

if 'categories' in df.columns:
    df['categories'] = df['categories'].apply(parse_list_column)

if 'images' in df.columns:
    df['images'] = df['images'].apply(parse_list_column)


# Feature engineering
# Combine all important text fields into one big string.
# This "text_for_embedding" column will later be used for
# SentenceTransformer embeddings.
df['text_for_embedding'] = (
    df['title'] + " " + df['description'] +
    " Brand: " + df['brand'] +
    " Category: " + df['categories'] +
    " Material: " + df['material'] +
    " Color: " + df['color']
).str.lower().str.strip()


#  Normalize numeric columns
if 'price' in df.columns:
    pmin, pmax = df['price'].min(), df['price'].max()
    df['price_norm'] = (df['price'] - pmin) / (pmax - pmin)


# Remove invalid or duplicate rows
df = df[df['title'] != ""]
df.drop_duplicates(subset=['title', 'brand'], inplace=True)
df.dropna(subset=['uniq_id'], inplace=True)


#Save cleaned dataset
output_path = "data/products_cleaned.csv"
df.to_csv(output_path, index=False)

print("Cleaned & saved:", output_path)
print("Final shape:", df.shape)
