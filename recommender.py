import os
import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# ==========================================================
# Paths
# ==========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

INDEX_FILE = os.path.join(BASE_DIR, "odoo_modules_index.faiss")
DATA_FILE = os.path.join(BASE_DIR, "merged_modules.json")

# ==========================================================
# Load Model
# ==========================================================

MODEL = SentenceTransformer("all-MiniLM-L6-v2")

# ==========================================================
# Load FAISS Index
# ==========================================================

INDEX = faiss.read_index(INDEX_FILE)

# ==========================================================
# Load Modules
# ==========================================================

with open(DATA_FILE, "r", encoding="utf-8") as f:
    MODULES = json.load(f)

# ==========================================================
# Search Function
# ==========================================================

STOP_WORDS = {
    "need", "needs", "want", "wants", "client", "customer", "system", 
    "management", "with", "from", "that", "this", "their", "there", 
    "them", "they", "have", "been", "were", "what", "where", "when", 
    "your", "only", "also", "and", "the", "for", "a", "an", "of", "to", "in"
}

def search(requirement, similarity_threshold=35):

    # Generate embedding
    embedding = MODEL.encode(
        requirement,
        normalize_embeddings=True,
        convert_to_numpy=True
    )

    embedding = embedding.astype(np.float32).reshape(1, -1)

    # Search ALL modules
    scores, ids = INDEX.search(embedding, len(MODULES))

    # Parse query words for boost
    raw_words = requirement.lower().split()
    query_words = []
    for w in raw_words:
        w_clean = w.strip(".,?!()\"':;-/\\")
        if len(w_clean) > 2 and w_clean not in STOP_WORDS:
            query_words.append(w_clean)

    # Fallback to all clean words if everything got filtered out
    if not query_words:
        query_words = [w.strip(".,?!()\"':;-/\\") for w in raw_words if len(w.strip(".,?!()\"':;-/\\")) > 1]

    results = []
    seen = set()

    for score, idx in zip(scores[0], ids[0]):

        if idx == -1:
            continue

        raw_similarity = float(score) * 100
        module = MODULES[idx]
        title = module.get("Title", "")

        # Avoid duplicate modules
        if title in seen:
            continue

        # Calculate keyword boost
        title_lower = title.lower()
        summary_lower = module.get("Summary", "").lower()
        category_lower = module.get("Category", "").lower()
        features_lower = module.get("Features", "").lower()

        word_boost = 0.0
        if query_words:
            for word in query_words:
                if word in title_lower:
                    word_boost += 20.0
                elif word in category_lower:
                    word_boost += 15.0
                elif word in summary_lower:
                    word_boost += 10.0
                elif word in features_lower:
                    word_boost += 5.0
            
            boost = word_boost / len(query_words)
        else:
            boost = 0.0

        similarity = round(raw_similarity + boost, 2)

        # Ignore weak matches
        if similarity < similarity_threshold:
            continue

        seen.add(title)

        results.append({
            "title": title,
            "source": module.get("Source", ""),
            "category": module.get("Category", ""),
            "summary": module.get("Summary", ""),
            "features": module.get("Features", ""),
            "url": module.get("URL", ""),
            "score": similarity
        })

    # Sort by similarity
    results.sort(key=lambda x: x["score"], reverse=True)

    return results