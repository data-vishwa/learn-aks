# Senior AI Engineer Interview Guide

Interactive guide for a senior AI engineer interview: RAG, agents, LLM gateways, fine-tuning, Azure, AKS and system design. Press Next, the diagram changes, one new idea appears.

![A lesson](docs/light.png)

- **74 lessons, 573 steps** with diagrams, code samples and sources
- **168 interview questions** with short model answers, also as flash cards
- **Two full system design cases**, box by box, with the words to say
- Works on phone, tablet and offline. No install, no tracking

| Part | What is inside |
|---|---|
| 1. Foundations | Tokens, inference, embeddings, parsing, chunking, hybrid search, reranking |
| 2. Production RAG | Tables, images, duplicates, refresh, permissions, latency, evaluation, text to SQL |
| 3. Agents | Tools, MCP, memory, runtime and framework, multi-agent, safety, tracing |
| 4. Models and Azure | Gateway, fallback, quotas, fine-tuning, Foundry, microservices, AKS, security, cost |
| 5. System design interview | HLD, LLD, sequence diagrams, two cases, mock interview, 4 week plan |

Full list: [PLAN.md](PLAN.md)

## Open it

Download the repo and open `index.html`.

## Change it

Lessons are JSON files in `guide/lessons/`. After a change:

```bash
python3 scripts/build.py guide
python3 scripts/site.py
```

## Good to know

- Companies, sizes, timings and prices in the examples are invented for teaching
- Cloud limits and names change. Each lesson links to its sources, so check them before a real decision
- References: [Mother of AI](https://github.com/jamwithai/production-agentic-rag-course), [AI Engineering by Chip Huyen](https://github.com/chiphuyen/aie-book), Microsoft Learn and the papers linked in the lessons. The text here is written new. This is not an official resource of any of them
