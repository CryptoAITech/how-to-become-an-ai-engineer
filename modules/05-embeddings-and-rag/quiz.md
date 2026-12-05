# Module 5 quiz: Embeddings, vector databases and RAG

14 questions. Answers at the bottom.

1. What is an embedding, and what does "similar meaning, close numbers" mean in practice?
2. In `embed.py`, "How do I return a laptop?" and "Can I send my computer back?" scored 0.62, while "The weather is lovely today." scored −0.05. What do scores near 1 and near 0 mean, and what measure is this?
3. In `search.py`, "my package never showed up" found "If tracking shows delivered but you cannot find the parcel, wait 48 hours." with a score of 0.46, though they share no words. Why can embeddings do that when keyword search can't?
4. Name one hosted way and one local way to get embeddings, and the one rule that applies to both.
5. Why do we split documents into chunks instead of embedding whole pages?
6. Fixed-size chunking at 20 tokens made 81 chunks; chunking by heading made 35. Which scored best on hit@1 (first place), and why did 20-token chunks do so badly?
7. What is hit@1 versus hit@3, and why measure both?
8. What does a vector database store with each vector, and what does an HNSW index trade away to be fast?
9. When would you pick pgvector, Qdrant or Pinecone?
10. Name the offline and the online halves of a RAG pipeline, and their steps.
11. A RAG answer is wrong. How do you tell whether retrieval or generation failed, and what do you log so you can tell?
12. For "What does error E-604 mean?", keyword search found "Payment errors", vectors found "E-311", and hybrid found "E-604". Why do vectors blur error codes, and how does reciprocal rank fusion combine two rankings?
13. On the 18-question test set, which method got 17 of 18 in first place, and what did it cost in latency compared with plain vectors?
14. Why did we make the citation a schema field (`source: Literal[1, 2, 3]`) instead of asking for "[1]" in free text? Name one wrong answer the cheap check caught and one it missed, and where you'd catch the second kind.

---

## Answers

1. A list of numbers (here 384) that a model produces for a piece of text. Texts with similar meaning get vectors that point in similar directions, so you can find related text by comparing numbers instead of words.
2. Cosine similarity: the cosine of the angle between two vectors. Near 1 means very similar meaning; near 0 means unrelated.
3. The model learned from huge amounts of text that "package never showed up" and "delivered but you cannot find the parcel" mean nearly the same thing, so their vectors are close. Keyword search only matches the same words.
4. Hosted: an embeddings API from a provider such as OpenAI, Google, Cohere or Voyage. Local: an open model like all-MiniLM-L6-v2 with sentence-transformers (free, data stays on your machine). Rule: embed documents and questions with the same model; vectors from different models don't mix.
5. One vector for a whole page blurs many topics together, so it matches nothing well. Small, focused chunks match specific questions, and you send fewer tokens to the model.
6. By heading: 16 of 18 first (60 and 250 tokens: 15; 20 tokens: 9). Tiny chunks cut facts apart (one even started mid-word), so the piece that matched didn't contain the whole answer.
7. hit@1: the right section is the first result. hit@3: it's somewhere in the top three. RAG usually sends the top few chunks, so hit@3 says whether the model can see the answer; hit@1 shows ranking quality.
8. The chunk text and metadata (doc, section, and so on). HNSW is approximate: it hops through a graph toward close points instead of checking every vector, trading a little recall for a lot of speed.
9. pgvector: you already run Postgres and want one database with SQL, joins and transactions. Qdrant: a dedicated open-source engine with strong filtering, self-hosted or in their cloud. Pinecone: a fully managed service with no servers to run.
10. Offline (ingest): chunk, embed, store. Online (per question): retrieve the top chunks, augment the prompt with them, generate the answer.
11. Check whether the right chunk was retrieved. If not, fix chunking or search; if it was and the answer is still wrong, it's generation (prompt or model). Log the question, the retrieved chunks and the answer.
12. An embedding captures meaning. The error-code sections all look alike ("E-... means ..."), and a code like "E-604" carries almost no meaning, so vector search picked the wrong code section (E-311). RRF gives each chunk 1/(60 + rank) from each list (rank starting at 1) and adds the scores, so chunks ranked high in either list rise.
13. Hybrid plus a cross-encoder reranker: 17 of 18 first (18 of 18 in the top three). About 34.5 ms per query versus 3.9 ms for vectors on this CPU.
14. The tiny model left free-text citations out in all three tests; a schema field can't be skipped and must be 1, 2 or 3. Caught: the Gold laptop answer "14 days" (the number isn't in the cited source). Missed: earbuds "8 hours with the charging case" (wrong, but every number is in the source). You catch that kind with evals: a test set with expected answers, or a judge model (Module 7).
