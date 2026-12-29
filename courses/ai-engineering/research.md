# Research notes: AI Engineering
All pages below were opened on 2026-12-28. Papers: abstract only.

| Claim | Number | Source |
|---|---|---|
| English token length | ~4 characters; 100 tokens ≈ 75 words | https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them |
| Always picking likely text gives bland, repetitive output | | https://arxiv.org/abs/1904.09751 |
| Facts in the middle of long inputs are used worst | | https://arxiv.org/abs/2307.03172 |
| Training and evaluation reward guessing over admitting doubt | | https://arxiv.org/abs/2509.04664 |
| Below this size, skip RAG | 200,000 tokens ≈ 500 pages | https://www.anthropic.com/news/contextual-retrieval |
| Top-20 retrieval failure rate | 5.7% → 3.7% → 2.9% → 1.9% | same |
| Agents: loop on tool feedback, stopping conditions, compounding errors, start simple | | https://www.anthropic.com/engineering/building-effective-agents |
| Acting on lookups reduces hallucination (HotpotQA, Fever) | | https://arxiv.org/abs/2210.03629 |
| Indirect prompt injection shown on real products | 2023 | https://arxiv.org/abs/2302.12173 |
| No known foolproof prevention; least privilege; human approval | | https://genai.owasp.org/llmrisk/llm01-prompt-injection/ |
| Grader types; capability vs regression; three passes at 75% | ≈ 42% | https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents |
| Model judge vs human agreement, and judge biases | over 80% | https://arxiv.org/abs/2306.05685 |
