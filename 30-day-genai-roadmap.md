# 30‑Day GenAI Roadmap (3 hours/day) — Kid‑Simple, Job‑Focused

Hi! Think of this like LEGO instructions. Every day, do small, clear steps. After 30 days, you’ll have **3 real projects** you can show for jobs.

---

## How to use this plan
- **Every day (3 hours):**
  1) **Warm‑up (10 min):** skim the notes.
  2) **Learn (45 min):** read/watch links.
  3) **Build (90 min):** code the tiny task.
  4) **Test + Share (35 min):** run it, write 3‑5 lines of “what I did” in README, push to GitHub.
- **Keep everything in one repo**: `genai-30-days` with folders `day01`, `day02`, … and `projects/`.
- **Tools you’ll use**: Python 3.11+, `uv` (fast package manager), VS Code (or any editor), GitHub, Hugging Face, LangChain, LangGraph, Chroma, RAGAS, TruLens, Gradio.

---

## One‑time setup (Day 0 – optional, ~45 min)
- Install Python & `uv` (super fast): https://docs.astral.sh/uv/  
  ```bash
  # macOS/Linux
  curl -LsSf https://astral.sh/uv/install.sh | sh
  # Windows (PowerShell)
  iwr https://astral.sh/uv/install.ps1 -UseBasicParsing | iex
  uv python install 3.11
  uv venv
  source .venv/bin/activate  # Windows: .venv\Scripts\activate
  ```
- Create a repo `genai-30-days` and a minimal project:
  ```bash
  uv add transformers datasets accelerate peft sentence-transformers          langchain langgraph chromadb ragas trulens_eval gradio          pydantic pdfminer.six faiss-cpu
  ```
- Make accounts: Hugging Face (https://huggingface.co/), LangSmith (optional, for tracing).

---

## What you’ll finish by Day 30
- **Project 1 — Docs Chatbot (RAG)**: PDF → chunks → embeddings → search → answer + sources (Gradio UI, deployed on HF Spaces).
- **Project 2 — Research Agent**: a LangGraph agent that plans → searches the web → summarizes → writes a brief, with human‑approval step.
- **Project 3 — Small Model Fine‑Tune**: a tiny transformer fine‑tuned with PEFT (e.g., text classifier), with clear eval and README.

Each project gets: clean README, demo GIF, and “How I built it” notes.

---

## DAILY PLAN (3 hours each)
(✅ = check when done. Keep links handy; open one, follow the steps, then build.)

### Day 1 — Meet your tools
- Learn (45m): Hugging Face Course (start here): https://huggingface.co/learn/llm-course/chapter1/1  
  Transformers docs (overview): https://huggingface.co/docs/transformers/index
- Build (90m): Write a Python script using `pipeline()` to do sentiment, translation, and summarization on 3 sample sentences.
- Share (35m): README: “What is a Transformer? What I ran today.” Push to GitHub.
- ✅ Notes: …

### Day 2 — Tokenizers & Pipelines
- Learn: HF Course “pipeline” & tokenizers intro (YouTube playlist): https://www.youtube.com/playlist?list=PLo2EIpI_JMQvWfQndUesu0nPBAtZ9gP1o
- Build: Print tokens for a sentence; try 2 different models; compare speed/quality.
- Share: Add screenshots of outputs.

### Day 3 — Datasets & tiny fine‑tune
- Learn: Datasets quickstart: https://huggingface.co/docs/datasets/quickstart  
  PEFT intro: https://huggingface.co/docs/peft/index
- Build: Load a small text dataset; train a tiny classifier with `transformers` + `peft` (a few epochs); save model to `./models/day03`.
- Share: Plot train/valid loss; note 3 lessons.

### Day 4 — NLP basics, metrics
- Learn: HF Course metrics chapter; Transformers “training” guide. 
- Build: Evaluate your classifier (accuracy, F1); write a `evaluate.py` that prints metrics.
- Share: What improved accuracy?

### Day 5 — Embeddings & search (semantic)
- Learn: Embedding Leaderboard (MTEB): https://huggingface.co/spaces/mteb/leaderboard  
  BGE‑M3 model card: https://huggingface.co/BAAI/bge-m3
- Build: Use `sentence-transformers` with `BAAI/bge-m3` to embed 20 docs; search top‑k.
- Share: “Keywords vs semantic” difference in 3 lines.

### Day 6 — Vector DB (Chroma) + Gradio
- Learn: Chroma docs: https://docs.trychroma.com/docs/overview/introduction  
  Gradio quickstart: https://www.gradio.app/guides/quickstart
- Build: Ingest small notes → Chroma; make a Gradio textbox to ask & get similar chunks.
- Share: short video/GIF of UI.

### Day 7 — Mini‑Project 0 polish
- Build: Clean code; add `.env.example`; add `Makefile` with `make ingest` & `make app`.
- Share: Post a short demo + README checklist.

---

### Day 8 — LangChain basics (LCEL)
- Learn: LangChain Quickstart: https://python.langchain.com/docs/get_started/quickstart  
  LCEL (Runnables): https://python.langchain.com/docs/concepts/lcel/
- Build: Create a simple chain: Prompt → Model → Parser; stream tokens to console.
- Share: Record a tiny clip.

### Day 9 — Tools & Retrievers
- Learn: LangChain retrievers & vector stores; Chroma integration.  
  Docs: https://python.langchain.com/docs/how_to/ and https://python.langchain.com/docs/integrations/vectorstores/chroma
- Build: Turn yesterday’s search into a retriever; wrap as a `Runnable` chain.
- Share: “What is a retriever?” in 2 lines.

### Day 10 — RAG v1 (naive)
- Learn: RAG tutorial Part 1: https://python.langchain.com/docs/tutorials/rag/  
  RAG concept: https://python.langchain.com/docs/concepts/rag/
- Build: Chunk PDF → embed (BGE‑M3) → store (Chroma) → retrieve → answer. Return sources.
- Share: Screenshot showing cited sources.

### Day 11 — Reranking & chunking
- Learn: BGE Reranker v2 m3: https://huggingface.co/BAAI/bge-reranker-v2-m3  
- Build: Add reranking on top‑k; experiment with chunk sizes/overlap; log latency & quality.
- Share: Table: chunk_size vs accuracy vs latency.

### Day 12 — Evaluation (RAGAS) + Tracing
- Learn: RAGAS: https://docs.ragas.io/en/stable/getstarted/  
  Tracing: https://python.langchain.com/docs/concepts/tracing/ (LangSmith optional: https://docs.smith.langchain.com/)
- Build: Create a tiny eval set; run RAGAS (faithfulness, answer relevance); add tracing.
- Share: Paste eval scores in README.

### Day 13 — **Project 1: Docs Chatbot** (build day)
- Build: Full Gradio app: upload PDF → chat with citations; eval with RAGAS; README with setup steps.
- (Optional) Deploy to HF Spaces: https://huggingface.co/docs/hub/spaces-gpus#gradio
- Share: Public link & short demo.

### Day 14 — Project 1 polish + post
- Build: Add error handling, timeouts, and “clear chat” button.
- Share: Write a LinkedIn post: problem → approach → demo → results.

---

### Day 15 — LangGraph basics
- Learn: LangGraph intro/tutorial: https://langchain-ai.github.io/langgraph/tutorials/workflows/  
  RealPython guide: https://realpython.com/langgraph-python-agents/
- Build: A graph with nodes: plan → act (tool) → summarize; show state transitions.
- Share: Diagram of nodes/edges.

### Day 16 — Tools + guardrails
- Learn: Agents (v0.3): https://python.langchain.com/docs/concepts/agents/  
- Build: Add tools: web search (dummy), calculator, and your retriever; add max‑steps guard.
- Share: “Why guardrails?” 2 lines.

### Day 17 — Memory & human‑in‑the‑loop
- Learn: LangGraph state & persistence; checkpointing.
- Build: Add memory to agent state; add a “need approval?” boolean step for risky actions.
- Share: Short clip of approval loop.

### Day 18 — Observability
- Learn: LangSmith Observability: https://docs.smith.langchain.com/observability
- Build: Connect traces; tag runs by branch/version; capture errors.
- Share: Screenshot of a trace tree.

### Day 19 — **Project 2: Research Agent** (build day)
- Build: Agent that: plans → searches → reads pages → writes a 1‑page brief with sources; add approval step; Gradio UI.
- Share: Demo + README.

### Day 20 — Project 2 eval + harden
- Learn: TruLens: https://www.trulens.org/  
- Build: Add evals (e.g., groundedness); add retries & timeouts; write unit tests for tools.
- Share: Before/after eval chart.

---

### Day 21 — Fine‑tuning small model
- Learn: Transformers training guide; PEFT docs: https://huggingface.co/docs/peft/index
- Build: Fine‑tune a small classifier or Q&A head with LoRA; log metrics.
- Share: Confusion matrix + lessons.

### Day 22 — Serving models
- Learn: vLLM: https://docs.vllm.ai/  and TGI: https://huggingface.co/docs/text-generation-inference/index
- Build: Serve a small model locally; compare latency for 20 prompts; note throughput.
- Share: Table of results.

### Day 23 — Better prompting & safety
- Learn: Prompt patterns in code; OWASP LLM Top 10: https://genai.owasp.org/llm-top-10/
- Build: Add prompt‑injection checks to RAG; include “Do not answer if source missing.”
- Share: Example blocked prompt.

### Day 24 — Project 3 scoping
- Plan: Pick a small dataset; write a crisp problem statement; design metrics.
- Build: Repo skeleton + baseline script; write an “Experiments.md”.

### Day 25 — **Project 3: Fine‑tune & eval** (build day)
- Build: Train with PEFT; evaluate; save artifacts; write “How to reproduce” steps.
- Share: Results table + chart.

### Day 26 — Deploy & demos
- Build: Simple demo with Gradio; optional deploy to HF Spaces; add badges/screens.
- Share: 60‑second demo video.

### Day 27 — Resume + GitHub polish
- Build: One‑page resume; pin 3 projects; add clear READMEs with screenshots and setup steps.
- Share: Short “I built these 3 things” post.

### Day 28 — Interview practice
- Do: 30 min coding (easy Python), 60 min system design for RAG/agents, 30 min ML basics, 30 min mock Q&A.
- Share: Notes of gaps to fix.

### Day 29 — Take‑home style task
- Build: Create a tiny “RAG eval harness” script (ragas + trulens) that anyone can run on a sample dataset.
- Share: Show scores & what they mean.

### Day 30 — Final demo day
- Build: Record 2‑3 minute videos for all 3 projects; make a portfolio README with links.
- Apply: 5 tailored applications.

---

## Handy links (official docs & solid tutorials)
- Hugging Face Course (LLMs): https://huggingface.co/learn/llm-course/chapter1/1
- Transformers docs: https://huggingface.co/docs/transformers/index
- Datasets: https://huggingface.co/docs/datasets/quickstart
- PEFT: https://huggingface.co/docs/peft/index
- Sentence‑Transformers: https://www.sbert.net
- MTEB leaderboard: https://huggingface.co/spaces/mteb/leaderboard
- BGE‑M3: https://huggingface.co/BAAI/bge-m3  |  BGE‑reranker‑v2‑m3: https://huggingface.co/BAAI/bge-reranker-v2-m3
- LangChain intro: https://python.langchain.com/docs/introduction/
- LCEL: https://python.langchain.com/docs/concepts/lcel/
- Tutorials (RAG/Agents): https://python.langchain.com/docs/tutorials/
- LangGraph tutorials: https://langchain-ai.github.io/langgraph/tutorials/workflows/
- RealPython LangGraph guide: https://realpython.com/langgraph-python-agents/
- RAGAS: https://docs.ragas.io/en/stable/getstarted/
- TruLens: https://www.trulens.org/
- LangSmith: https://docs.smith.langchain.com/observability
- Chroma: https://docs.trychroma.com/docs/overview/introduction
- vLLM: https://docs.vllm.ai/
- TGI: https://huggingface.co/docs/text-generation-inference/index
- Gradio: https://www.gradio.app/guides/quickstart
- HF Spaces deploy: https://huggingface.co/docs/hub/spaces-gpus#gradio
- OWASP LLM Top 10: https://genai.owasp.org/llm-top-10/

---

## Reality check (kind but honest)
3 hours/day for 30 days won’t make you an all‑knowing expert, but it **will** give you **3 solid, working projects** and the right vocabulary to be a serious candidate. Focus on **shipping**, not perfection. Keep going!