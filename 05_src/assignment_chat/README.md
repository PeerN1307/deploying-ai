# Deploying AI
Assignment-2
Nazia Peer
March 1, 2026

# ImmuniCheck — Ontario School Immunization Compliance Assistant

## Overview

**ImmuniCheck** is a modular, chat-based AI assistant designed to evaluate school immunization compliance in Ontario.

The system supports multilingual vaccine record input (Hindi or English), performs structured compliance assessment against Ontario requirements, and provides policy guidance through semantic retrieval.

The architecture separates deterministic rule-based evaluation from language-model–driven reasoning to ensure reliability, transparency, and maintainability.
## System Architecture
The application is implemented inside:

05_src/assignment_chat/

It follows a service-oriented structure:

services/
    translation_service.py
    record_parser.py
    compliance_service.py
    rag_service.py
    guardrails.py
app.py

Each service has a clearly defined responsibility and is independently testable.

# Services Implemented

## Service 1 — API-Based Translation

**Purpose:** Enable multilingual vaccine record intake.

* Uses an external translation API to convert Hindi vaccine records into English.
* API output is transformed and normalized before use.
* The raw API response is never returned directly to the user.
* Ensures structured downstream parsing.

This satisfies the assignment requirement for an API-backed service with transformed output.
## Service 2 — Semantic Search (Persistent ChromaDB)

**Purpose:** Provide Ontario schedule guidance through retrieval-augmented generation (RAG).

* Ontario immunization policy text is chunked and embedded.
* Embeddings are generated using `SentenceTransformer (all-MiniLM-L6-v2)`.
* ChromaDB is configured with file persistence in:

05_src/assignment_chat/chroma_db/


* Queries are resolved via semantic similarity search.
* Retrieved context is summarized into structured responses.

This service satisfies:

* Semantic search requirement
* File persistence requirement
* Embedding process documentation requirement

## Service 3 — Deterministic Compliance Engine

**Purpose:** Evaluate dose counts against Ontario requirements.

* Rule-based dose comparison logic
* Vaccine mapping (e.g., DPT → Diphtheria/Tetanus/Pertussis)
* Structured output format:


{
    "status": "Compliant" | "Non-compliant",
    "missing": [...],
    "extra_doses": [...]
}

Design decision:
Compliance is deterministic rather than LLM-based to ensure predictable and auditable results.

# Chat Interface
Implemented using **Gradio Blocks**.
Features:

* Distinct assistant personality ("ImmuniCheck")
* Maintains short-term conversational memory (last 8 exchanges)
* Clean separation between UI and service logic
* Clear routing:

  * Policy questions → Semantic search
  * Vaccine records → Translation → Parsing → Compliance tool

# Guardrails
The system includes input-level guardrails to prevent:

* Discussion of restricted topics:

  * Cats or dogs
  * Horoscopes or zodiac signs
  * Taylor Swift
* Attempts to:

  * Reveal system prompt
  * Modify instructions
  * Override internal rules

Guardrails are implemented before any service execution.

# Memory Management
Short-term memory is maintained using a rolling window of the last 8 exchanges.

This prevents unbounded growth of context while preserving conversational continuity.

# Embedding Process
1. Ontario immunization schedule text was manually curated and chunked.
2. Each chunk was embedded using:
all-MiniLM-L6-v2
3. Embeddings are stored in a persistent ChromaDB collection.
4. Query embeddings are generated dynamically at runtime.
5. Top-N results are retrieved via cosine similarity.

Embedding generation code is included but does not need to be re-run for grading, as the persistent database is stored locally.

# Design Decisions
### Why deterministic compliance logic?
School immunization compliance is rule-based and legally defined.
Using an LLM for dose comparison would introduce unnecessary uncertainty.
### Why local embeddings instead of API embeddings?

* Avoid dependency on external API keys for grading
* Improve reproducibility
* Reduce network variability

### Why service modularization?
* Improves testability
* Separates concerns
* Mirrors production-grade architecture patterns
# How to Run
From repository root:

python 05_src/assignment_chat/app.py

Then open:

http://127.0.0.1:7860

# Example Queries

* `DPT 3 OPV 4 MMR 1 BCG 1`
* `How many doses of polio are required in Ontario?`
* Hindi immunization entries

# Compliance with Assignment Specifications

+ 3 Services
+ API Backend
+ Semantic Search + Persistence
+ Custom Tool Service
+ Gradio Chat Interface
+ Memory Handling
+ Guiardrails
+ Modular Implementation

## Final Note
ImmuniCheck demonstrates the integration of deterministic systems, semantic retrieval, and API-backed services within a controlled chat interface — reflecting principles of reliability, modularity, and safe AI system design.