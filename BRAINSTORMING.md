# Brainstorming - RessCovery

This document is intentionally rough. It is a place to capture ideas quickly.

## Core question

How can I consistently find **high-signal** resources on specific technical topics, while avoiding repeated basics and clickbait?

## Target topics (initial)

- RAG in modern AI systems
- Agent frameworks and agent architecture patterns
- AI coding workflows
- Managing multiple coding agents effectively

## Source ideas

- Hacker News (new + top stories)
- Medium tags/publications
- Dev blogs (OpenAI, Anthropic, etc.)
- GitHub trending repos + release notes
- Podcasts with transcripts
- Curated newsletters
- X/Twitter lists (if API or alt ingestion is possible)

## Early pipeline idea

1. Ingest:
- Pull links + metadata (title, author, date, source, url)

2. Normalize:
- Convert to common schema

3. Relevance:
- Topic matching (keywords / embeddings)

4. De-duplication:
- URL normalization + semantic similarity checks

5. Novelty scoring:
- Penalize "already known" concepts
- Reward new patterns, benchmarks, failures, or contrarian takes

6. Output:
- Short curated digest (daily or weekly)

## Simple scoring ideas

- Relevance score: topic similarity
- Novelty score: distance from existing saved content
- Credibility score: source quality + technical depth indicators
- Actionability score: includes code, benchmarks, architecture details

Final score could be weighted sum with manual tuning.

## "Already know this" filter ideas

- Maintain a knowledge profile file:
- Key concepts I know well
- Repeated claims to down-rank
- Preferred depth level

- Tag each consumed item with:
- `new_insight`
- `known_but_useful`
- `too_basic`
- `clickbait`

Use this feedback loop to improve ranking.

## Storage ideas

- `data/raw/*.json` for source snapshots
- `data/processed/*.json` for ranked results
- `notes/` for personal annotations
- `digest/YYYY-MM-DD.md` for periodic outputs

## MVP decisions to make

- Source 1 to implement first (HN is easiest)
- Scheduling method (`cron` vs GitHub Actions)
- Ranking approach first (`keyword` vs `embedding`)
- Local-only vs cloud storage

## First concrete milestone

Implement one script that:

- Fetches a small set of Hacker News posts
- Filters for topic keywords
- Outputs `digest/today.md`

If this works reliably, add one new source at a time.
