import faiss
import os
import pickle
import numpy as np
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

EMBED_FILE = "data/vector_store.faiss"
META_FILE = "data/metadata.json"

from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def get_embedding(text: str):
    return model.encode([text])[0].astype("float32")

def load_index():
    if os.path.exists(EMBED_FILE):
        return faiss.read_index(EMBED_FILE)
    return faiss.IndexFlatL2(384)

def save_index(index):
    faiss.write_index(index, EMBED_FILE)

def search_query(index, query_vector, k=1):
    D, I = index.search(np.array([query_vector]), k)
    return I[0], D[0]

def save_metadata(metadata):
    with open(META_FILE, "wb") as f:
        pickle.dump(metadata, f)

def load_metadata():
    if os.path.exists(META_FILE):
        with open(META_FILE, "rb") as f:
            return pickle.load(f)
    return {}
