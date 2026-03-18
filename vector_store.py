from embeddings import get_embeddings, transform_query

jobs_data = []
texts_db = []
embeddings_db = []

def store_data(jobs):
    global jobs_data, texts_db, embeddings_db
    jobs_data = jobs
    
    # combine text for embedding
    texts_db = [job["title"] + " " + job["skills"] for job in jobs]
    
    embeddings_db = get_embeddings(texts_db)

def search(query):
    query_emb = transform_query(query)

    scores = []
    for i, emb in enumerate(embeddings_db):
        score = sum(query_emb * emb)
        scores.append((jobs_data[i], score))

    scores.sort(key=lambda x: x[1], reverse=True)
    return scores[:3]