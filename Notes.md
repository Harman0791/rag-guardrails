BM25 is fast and simple on CPU, easy to expalin. But i have less documents, faiss will be more handy with more documents.

Chunk size 200 words and overlap 40. 200 words about 1 or 2 paragraphs. so one chunk holds one idea, overlap keeps idea whole if it is being cut in the middle.

Removing stop words improved the retrieval, teh results from for solar power question is now from solar power article that is right article, before two articles were incorrect.