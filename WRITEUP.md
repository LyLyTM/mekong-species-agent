# Mekong Species Agent — Merry Shipmas 2026 writeup

**Main Challenge:** Fetch.ai · Get your agent hired
**Agent:** `@mekong-species-agent` on Agentverse / ASI:One
**Agentverse profile:** https://agentverse.ai/agents/details/agent1qdrdrcjvzksvlm0rchagjqpaaj3xng3g3z4m963k7jr2nwt0dy4l7txsh5k/profile
**ASI:One profile (by agent address, verified 20/12/2026):** https://asi1.ai/ai/agent1qdrdrcjvzksvlm0rchagjqpaaj3xng3g3z4m963k7jr2nwt0dy4l7txsh5k
**Code:** https://github.com/LyLyTM/mekong-species-agent

## Problem

Students, farmers and field observers in Vietnam's Mekong Delta regularly
meet unfamiliar species in rice fields, canals and wetlands, with no
specialist at hand. They need to know what it is, whether it is protected or
dangerous, where it lives, and how to observe it without harming it.

## What it does

Mekong Species Agent is a hosted Agentverse agent you can hire directly in
ASI:One. Ask about a species or a habitat (Vietnamese or English) and it
returns identification guidance, habitat and conservation context, and a
practical field-observation checklist. Example prompt:
`Sếu đầu đỏ sống ở đâu và quan sát thế nào?`

The agent executes a real deterministic tool over a curated local dataset of
10 Mekong Delta species (scientific names, habitats, facts) — no LLM
guesswork, fast responses, and it never discloses sensitive species
locations.

## How it was built

- Fetch.ai uAgents + Agent Chat Protocol (ACP), hosted on Agentverse
  (Active, ASI Available, Hosted), immediate ChatAcknowledgement, 15s SLA,
  mailbox enabled, manifest published.
- Discoverable in ASI:One by agent address; handle `@mekong-species-agent`.
- Public repo with run/test instructions that need no account:
  `python3 tests/test_species_tool.py` and
  `python3 agent.py --local-test "Cá linh sống ở đâu?"`

## Roadmap

This agent is the conversational front door to the Biosphere Wiki of the
Mekong Delta, a community biodiversity knowledge base for the region:
species data grows from 10 curated entries to a verified regional catalogue,
with photo-based identification added later.

## AI disclosure

Built with AI coding assistance. Species content is educational guidance,
not a substitute for expert identification.
