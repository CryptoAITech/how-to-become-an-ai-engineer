# Module 5 exercises

Setup is in `code/README.md` (Module 3's environment plus five packages, a local Postgres with pgvector, and the local stand-in server for answers). Reference code for every lesson is in `code/`. All of it was run for the video, and the recorded outputs are in `code/_outputs/`. Embeddings, reranking and answers come from small local models, so a frontier model would answer better, but the method is the point.

## 5.1 Embeddings
Add three facts and three questions of your own to `code/lesson_5_1/search.py`.
*Done when:* you find one question it gets wrong, and can explain why (shared words? two facts that mean nearly the same thing?).

## 5.2 Chunking
Add a sentence chunker (one or two sentences per chunk) to `STRATEGIES` in `code/lesson_5_2/chunkers.py`, then rerun `compare.py` and `hit_rate.py`.
*Done when:* you know its chunk count, hit@1 and hit@3, and where it lands compared with "by heading" (16 and 18).

## 5.3 Vector databases
Add a filter on the `doc` column to the SQL query in `code/lesson_5_3/pg_store.py`, so it only searches the shipping page. Then do the same in `qdrant_store.py` with a payload filter.
*Done when:* both return only shipping sections, and you've timed the query with and without the filter.

## 5.4 A basic RAG pipeline
Ask `code/lesson_5_4/rag.py` five questions of your own. Print the retrieved sections for each.
*Done when:* every miss is labeled "retrieval" (the right section wasn't retrieved) or "generation" (it was, and the answer is still wrong).

## 5.5 Hybrid search and reranking
Add a few stop words (for example "what", "the", "do", "i") to the BM25 tokenizer in `code/lesson_5_5/hybrid.py`, then rerun `evaluate.py`.
*Done when:* you have the before and after hit@1 and hit@3 for keyword and hybrid, and can say whether the change helped.

## 5.6 Citations and refusals
Add a check to `check()` in `code/lesson_5_6/cited.py` that flags an answer whose key words (nouns and numbers) don't appear in the cited source.
*Done when:* your check flags the wrong earbuds answer or explains why it can't, and still passes the correct CarePlus answer.

## Project 1: RAG assistant
Point `code/lesson_5_7/app.py` at your own documents (Markdown with headings), write twenty test questions with a must-contain answer each, plus a few out-of-scope ones, and run `measure.py`.
*Done when:* every in-scope answer passes the check, every out-of-scope question is refused, and you've written down hit rate, p50/p95 latency and cost per question.
