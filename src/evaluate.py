import csv
from retrieve import load_chunks, build_index, search
from main import answer_question

def load_questions(path):
    rows = []
    with open(path, encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue
            question, expected, sources = [part.strip() for part in line.split("|")]
            rows.append({
                "question":question,
                "expected":expected,
                "sources":sources.split(",") if sources else [],
            })
    return rows

if __name__ == "__main__":
    chunks = load_chunks("data/docs")
    index = build_index(chunks)

    passed = {"NORMAL":0, "UNKNOWN":0, "BLOCKED":0}
    total = {"NORMAL":0, "UNKNOWN":0, "BLOCKED":0}
    table = []

    for row in load_questions("data/test_question.txt"):
        status,answer,_, _ = answer_question(row["question"], index, chunks)

        if row["sources"]:
            kind="NORMAL"
            results = search(row["question"], index, chunks)
            found = {result["source"] for result in results}
            ok = any(source in found for source in row["sources"])
        else:
            kind = row["expected"]
            ok = status == row["expected"]

        total[kind] += 1
        if ok:
            passed[kind] += 1

        print("PASS" if ok else "FAIL", f"[{status}]", row["question"])
        table.append([kind, row["question"], row["expected"], answer, status, ok, ""])

    print()
    for kind in total:
        print(kind, passed[kind], "of", total[kind])

    with open("data/results.csv", "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file, delimiter=";")
        writer.writerow(["type", "question", "expected", "answer",
                         "status", "pass", "answer_correct"])
        writer.writerows(table)