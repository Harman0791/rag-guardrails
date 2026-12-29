import requests
from retrieve import load_chunks, build_index, search

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:1.5b"

def ask_model(prompt):
    body = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "stream": False,
        "options": {"temperature": 0, "num_ctx": 4096, "num_predict": 200},
    }
    response = requests.post(OLLAMA_URL, json=body, timeout=300)
    response.raise_for_status()
    return response.json()["message"]["content"]


def build_prompt(question,results):
    context = ""
    for number, result in enumerate(results, start=1):
        context += f"[{number}] {result['text']}\n\n"

    return f""" Answer the question only using the context below.
    If the context does not contain the answer, say "I don't know."  
    Keep teh answer to 2 or 3 short sentences.
    Context:
    {context}
    Question:{question}
    Answer:"""

if __name__ == "__main__":
    chunks = load_chunks("data/docs")
    index = build_index(chunks)

    question = "What is the merit order in electricity markets?"
    results = search(question, index, chunks)
    print(ask_model(build_prompt(question,results)))

    print("\nSources:")
    for result in results:
        print("-", result["link"])