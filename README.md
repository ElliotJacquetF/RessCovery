# RessCovery

RessCovery is a simple, practical project to automate **resource discovery** for technical topics I care about.

## Why this project exists

I want a better way to stay up to date on fast-moving AI topics like:

- Retrieval-Augmented Generation (RAG) and agentic systems
- AI coding workflows and multi-agent management

The problem: most feeds are noisy. It is easy to find repeated content, shallow summaries, or clickbait.

The goal of RessCovery is to collect high-signal resources on a regular basis and keep only what is actually worth reading.

## Project principles

- Start small and practical
- Prefer simple automation over complex architecture
- Keep everything as a work in progress
- Optimize for signal quality, not quantity

## Initial vision

Build a lightweight pipeline that:

1. Pulls content from a few sources (e.g. Hacker News, Medium, newsletters, curated feeds)
2. Filters/ranks items for relevance and novelty
3. Stores selected resources in a clean, searchable format
4. Surfaces a shortlist for review

## MVP scope (first version)

- A small set of sources
- Basic scheduled collection
- Minimal relevance filtering (keyword/topic based)
- A local storage format (`json` or `md`)
- A simple review output (daily/weekly list)

No heavy UI and no complex infra for now.

## Non-goals (for now)

- Perfect recommendation quality
- Large-scale crawling infrastructure
- Full production deployment

## Repository roadmap

- `README.md`: motivation, scope, and approach
- `BRAINSTORMING.md`: raw ideas and experiments
- `src/`: scripts for collecting and ranking resources (to be added)
- `data/`: collected resources (to be added)

## Status

Project setup and direction are defined. Implementation starts with a minimal collector and one source.

## Agent MVP Smoke Test

A short smoke test should be run to verify the basic functionality of the agent MVP. This includes:

- Running the main collection script (if available)
- Checking that at least one resource is collected and stored in the expected format
- Verifying that the output can be reviewed as described in the MVP scope

This test ensures the core pipeline works end-to-end before adding more features or sources.
