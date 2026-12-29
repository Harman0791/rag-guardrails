from pathlib import Path


def chunk_text(text,size,overlap):
    words = text.split()
    step = size - overlap
    chunks = []

    for start in range(0, len(words), step):
        end = start + size
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        if end >= len(words):
            break
    return chunks

def load_chunks(folder, size=200, overlap = 40):
    all_chunks = []

    for file_path in sorted(Path(folder).glob("*.txt")):
        content = file_path.read_text(encoding="utf8")
        link,text = content.split("\n",1)

        for chunk in chunk_text(text,size,overlap):
            all_chunks.append({
                "source":file_path.stem,
                "link":link,
                "text":chunk,
            })
    return all_chunks

if __name__ == "__main__":
    chunks = load_chunks("data/docs")
    print("Number of Chunks: ",len(chunks))
    print(chunks[0])


