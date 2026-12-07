# Applied AI Engineering — Self-Study Portfolio

Code from a self-directed training track I've been running since August 2026, moving from a
10-year telecom/network pre-sales background into applied AI engineering. All data used in the
exercises below is fictional (product specs, RFP requirements, etc.) — nothing here is derived
from any employer's or client's confidential material.

## Modules

- **01-sw-fundamentals** — Python fundamentals exercises (CLI tool, tests)
- **02-web-api** — HTTP/REST API basics, error handling, requests practice
- **04-claude-api** — Claude API: basic calls, streaming, structured output, tool use
- **05-agents** — Agent loops, embeddings, a minimal RAG demo, and an MCP client/server
- **06-capstone** — Two end-to-end projects:
  - **project1-rfp**: a RAG pipeline that fills in ○/× verdicts for RFP technical requirements
    against a (fictional) product spec + past Q&A corpus, using Claude for judgment and Voyage AI
    embeddings for retrieval. See its own
    [README](06-capstone/project1-rfp/README.md) for the evaluation methodology — including a
    contradiction-detection metric and a self-correcting retry loop that cut the contradiction
    rate from 25% to 7.5% without regressing verdict accuracy.
  - **project2-eval**: retrieval precision/recall evaluation harness built to go beyond pass/fail
    accuracy and surface retrieval-quality issues that accuracy alone misses.

## Why this exists

Ten years of technical pre-sales for enterprise telecom carriers taught me how to translate
business requirements into technical designs. This track is about adding the other half:
building and evaluating the AI systems themselves, not just proposing them.
