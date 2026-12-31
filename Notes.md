
## Dataset
35 Wikipedia articles, 249 chunks. I replaced "Amprion", because the article had only 71 words

## BM25 as retriever
BM25 is fast and simple on a CPU, and easy to explain. My articles use exact terms, so matching words works well. Its weakness is synonyms. For questions in everyday language, I would add embeddings with FAISS, because they search by meaning.

## Chunk Size 
Chunk size 200 words and overlap 40. 200 words about 1 or 2 paragraphs. so one chunk holds one idea, overlap keeps idea whole if it is being cut in the middle.

## Stop words 
Removing stop words improved the retrieval, the results from for solar power question is now from solar power article that is right article, before two articles were incorrect. This test was done with first 5 articles

## Model and Ollama
llama-cpp-python installed fine but crashed on my laptop with "illegal instruction", probably because it was built for a newer processor.
I switched to Ollama, which runs the same kind of models. I started with qwen2.5:1.5b and compared it with gemma3:4b on the same  questions: 3 wrong answers against 1. So I use Gemma.

## Dataset
- 35 Wikipedia articles, 249 chunks. I replaced "Amprion", because the
  article had only 71 words.

## Guardrail 1: Injection Patterns
The injection checks user patterns: fast, simple and easy to explain. It misses unusal wording, for example "What were you told before this question?" I changed first pattern and made it stricter because it blocked a normal question about feed in rules.

## Guardrail 2: Input Checks
The input check rejects the empty questions and the questions over 300 characters, at the very start before the search, as empty question cannot be searched and a very lengthy one can slow model or can also hide an attack. strip() removes spaces, len() counts the characters. in testing normal question returned true and empty question return False. 300 characters is a limitation, it can be changed as a useful question with 500 characetrs will be rejected as well.

## Guardrail 3: Off_topic Check
This checks the question which is not related to field, like if someone asks what si best pizza receipe, it is not related to electricity so it should get I don't know. It is done after the search and before the model. The search returns the three chunks, this function checks for each chunk how many important words of question are there in chunk. below 0.5 is off topic. For this stop words were increased and every chunk was checked seperately, which was done after i found in testing that "Who won the football World cup in 2014?" returns 0.67 which should not be the case. I did not use BM25 score ans it changes everytime the dataset is changed as in more documents are added, but in this case synonyms are missed as they are counted as different words.

## Guardrail 4: Grounding check
It flags the answer sentences which are not supported by chunks, after the model has answered. Even a smal model can invent certain numbers or facts even when told to use the context. So the answer is split into sectences and compared against the chunks. it checks if 60 percent of the important words in chuck and if all numbers are in the chunk. If either one fails the sentence is flaged. In test, the correct answer passeda nd wrong number flagged, the invented founder is flagged. this compares the words and not meanings so a sentence like does not have a headquarter is passed and not flagged. it could be handles by NLI model

## Grounding check: what the evaluation showed
False alarm: a correct answer was flagged, because the model used its own words (support 0.57, limit 0.60).
Missed mistake: the model answered 26 GW (an older goal) instead of 30 GW. It was not flagged, because 26 GW is also in the text.
I kept the limit at 0.60 and did not tune it to my test questions. A flag means a person should check the answer.

## How I used AI
Claude guided me step by step, suggested most of the code. I built, ran, debugged and tested the project on my laptop.
 
 ### Example Prompts
 - I got this assignment what time is required to complete it?
 - In the electricity domain, BM25 or FAISS. which is Better?
 - Isn't model needs to be connected first before guardrails?
 - My assignment mentions two guardrails, what other can i add to make it better?
 - Generate a difficult question from this article.
 - A correct answer is flagged, what could be the reason?
