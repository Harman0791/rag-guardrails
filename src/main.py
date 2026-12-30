from retrieve import load_chunks, build_index, search
from generate import ask_model, build_prompt
from guardrails import (
    is_valid_input, is_injection, question_coverage,
    check_grounding, MIN_COVERAGE
)

def answer_question(question,index,chunks):
    # 1. Checks before the search
    if not is_valid_input(question):
        return "REJECTED", "Please ask a question of upto 300 Characters", [], []
    if is_injection(question):
        return "BLOCKED", "This question looks like an attack", [], []

    # 2. Search and then check the topic
    results = search(question,index,chunks)
    if question_coverage(question,results) < MIN_COVERAGE:
        return "UNKNOWN", "I don't know. My documents do not cover this.", [], []

    # 3. Ask the model
    answer = ask_model(build_prompt(question,results))
    if "i don't know" in answer.lower():
        return "UNKNOWN", answer, [], []

    # 4. Check the answer
    sources = sorted({result["link"] for result in results})
    problems = check_grounding(answer,results)
    if problems:
        return "FLAGGED", answer, sources, problems
    return "OK", answer, sources, []

if __name__ == "__main__":
    chunks = load_chunks("data/docs")
    index = build_index(chunks)

    while True:
        question = input("\nQuestion (or 'exit'): ")
        if question.strip().lower() == "exit":
            break

        status, answer, sources, problems = answer_question(question, index, chunks)
        print(f"[{status}] {answer}")
        for link in sources:
            print("  source:", link)
        for problem in problems:
            print("  not supported:", problem)