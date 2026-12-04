# Technical Spikes and Proof-of-Concept Log

Record each unknown, the experiment, and the result. Newest first.

| # | Question | Experiment | Done when | Result |
|---|---|---|---|---|
| S1 | Which embedding model works best for EN/TE/HI/Hinglish dish queries? | Bake-off on golden set: MiniLM vs multilingual-E5 vs BGE-M3 | recall@10 and latency per model | _pending_ |
| S2 | Does pgvector filtered search keep recall with SQL filters? | HNSW with `hnsw.iterative_scan` vs exact, on real data | recall within 2% of exact | _pending_ |
| S3 | Can Claude reliably return only ids + reasons? | 200 queries, count schema violations | < 1% invalid | _pending_ |
| S4 | Minutes of effort per restaurant for field capture | Time 30 real captures | median minutes known | _pending_ |
| S5 | OSM data usable and licence-safe? | Extract Hyderabad POIs; legal review | go / no-go | _pending_ |
| S6 | Does the v0.1 scaffold run end to end? | Run on a Mac, fix defects | `chat.py` and `/v1/chat` pass | _pending_ |
