from langchain_ollama import OllamaEmbeddings
import numpy as np

# Model ek hi baar load hota hai
# embedding_model = OllamaEmbeddings(model="all-minilm")

embedding_model = OllamaEmbeddings(model="nomic-embed-text")


def get_embedding(text):
    """Text ko vector (embedding) mein convert karta hai"""
    embedding = embedding_model.embed_query(text)
    return np.array(embedding)

def get_matching_score(resume_text, jd_text):
    """Resume aur JD ke embeddings ke beech cosine similarity nikalta hai"""
    resume_emb = get_embedding(resume_text)
    jd_emb = get_embedding(jd_text)

    # Cosine similarity formula manually (scikit-learn ki zarurat nahi)
    cosine_sim = np.dot(resume_emb, jd_emb) / (
        np.linalg.norm(resume_emb) * np.linalg.norm(jd_emb)
    )
    return round(float(cosine_sim) * 100, 2)