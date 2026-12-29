# Research notes: Open-Weight Models and Their Layers
Opened 2026-12-28. "Abstract" = only the abstract was read; "text" = the relevant passage was read too.

| Claim | Number | Source |
|---|---|---|
| Open weights leave out training code, dataset, full data details | | https://opensource.org/ai/open-weights |
| Open source AI also needs code and data information | | https://opensource.org/ai/open-source-ai-definition |
| Llama 3.1 licence: ask Meta above this size | 700M monthly users | https://www.llama.com/llama3_1/license/ |
| Qwen3-8B config | 36 layers, 4096 wide, 12288 FF, vocab 151936, 32 heads / 8 KV | https://huggingface.co/Qwen/Qwen3-8B/blob/main/config.json |
| Qwen3-8B parameters (Hugging Face metadata; matches our count) | 8,190,735,360 | https://huggingface.co/Qwen/Qwen3-8B |
| Qwen3-8B files; tensor names and shapes read from file 1's header | 16.38 GB | https://huggingface.co/Qwen/Qwen3-8B/tree/main |
| Qwen3-8B context; YaRN caveat | 32,768 native; 131,072 stretched | model page |
| Qwen3-30B-A3B parameters (metadata; matches our count) | 30,532,122,624; active 3.35B calculated | https://huggingface.co/Qwen/Qwen3-30B-A3B/blob/main/config.json |
| Attention, masking, position-wise feed-forward, weight tying | | https://arxiv.org/abs/1706.03762 (text) |
| Similar words, similar vectors | | https://arxiv.org/abs/1301.3781 (abstract) |
| Attention weights are weak explanations | | https://arxiv.org/abs/1902.10186 (abstract) |
| Gated feed-forward variants improve quality | | https://arxiv.org/abs/2002.05202 (abstract) |
| Feed-forward as key-value memories; layers 1-9 vs 10-16 | 16-layer model | https://arxiv.org/abs/2012.14913 (text) |
| Residual connections ease training of deep networks | | https://arxiv.org/abs/1512.03385 (abstract) |
| RMSNorm | | https://arxiv.org/abs/1910.07467 (abstract) |
| Guesses refine layer by layer | | https://arxiv.org/abs/2303.08112 (abstract) |
| Removing deeper layers, QA scores hold | up to half | https://arxiv.org/abs/2403.17887 (abstract) |
| GQA near full quality, near MQA speed | | https://arxiv.org/abs/2305.13245 (abstract) |
| MLA cache cut vs DeepSeek 67B | 93.3% | https://arxiv.org/abs/2405.04434 (abstract) |
| DeepSeek-V3 | 671B total, 37B active, 61 layers, first 3 dense | https://arxiv.org/abs/2412.19437 (text) + config |
| RoPE encodes relative position by rotation | | https://arxiv.org/abs/2104.09864 (abstract) |
| Gemma 3: 5 local to 1 global, pre- and post-norm, small quality impact | 1,024 window, 62 layers | https://arxiv.org/abs/2503.19786 (text); config from Unsloth's copy |
| gpt-oss: MoE weights over 90%, MXFP4 | 4.25 bits, 16 GB | https://arxiv.org/abs/2508.10925 (text) + config |
| Mixtral: no obvious expert-by-topic pattern | | https://arxiv.org/abs/2401.04088 (text) |
| MoE training difficulties | | https://arxiv.org/abs/2101.03961 (abstract) |
| 3-4 bit quantization, negligible loss | 175B models | https://arxiv.org/abs/2210.17323 (abstract) |
| Linear attention: cost grows linearly, works like an RNN | | https://arxiv.org/abs/2006.16236 (abstract) |
| Qwen4-35B-A3B: 10 × (3 linear + 1 sparse), all MoE | 40 layers | https://huggingface.co/Qwen/Qwen4-35B-A3B |

Calculated: KV cache per token = layers × 2 × KV heads × head size × 2 bytes. Qwen3-8B: 147,456 bytes; × 32,768 = 4.83 GB.
Gemma 3 27B slots at 131,072: 10 × 131,072 + 52 × 1,024 = 1,363,968 vs 8,126,464.
