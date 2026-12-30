import re
from rank_bm25 import BM25Okapi
from ingest import load_chunks

STOP_WORDS = {
    "a", "an", "the", "is", "are", "was", "what", "how", "why", "when",
    "does", "do", "did", "have", "has", "of", "in", "on", "to", "for",
    "and", "or", "much", "many", "it", "that", "this", "with", "by",
    "who", "which", "where", "can", "could", "will", "would", "were", "be",
}

def tokenise(text):
    words = re.findall(r"\w+", text.lower())
    return [ word for word in words if word not in STOP_WORDS]

def build_index(chunks):
    tokenised = [tokenise(chunk["text"]) for chunk in chunks]
    return BM25Okapi(tokenised)

def search(question,index,chunks,k=3):
    scores = index.get_scores(tokenise(question))
    ranked = sorted(range(len(chunks)),key=lambda i: scores[i], reverse=True)
    results = []
    for i in ranked[:k]:
        results.append({**chunks[i],"score":float(scores[i])})
    return results

if __name__ == "__main__":
    chunks = load_chunks("data/docs")
    index = build_index(chunks)

    questions =[ 
        "What is the merit order?",
        "How much solar power does Germany have?",
        "What is the best Pizza recipe?",
    ]

    for question in questions:
        print("QUESTION:", question)
        for result in search(question, index, chunks):
            print(round(result["score"], 2), result["source"])
        print()
    