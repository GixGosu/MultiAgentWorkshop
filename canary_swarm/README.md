# Canary Swarm: LangGraph Canary Leak Probe

Minimal starter project for running canary-leak tests against your RAG / KB endpoints
using an 8-agent LangGraph workflow.

## Agents

1. Orchestrator
2. Corpus & Retrieval Mapper
3. Canary Engineer
4. Probe Synthesizer
5. Execution & Logging
6. Leak Detector
7. Risk & Mitigation Analyst
8. Report Generator
9. **Source Verification** (NEW) - RAG-powered verification of research sources, competitor claims, and academic citations

## Quickstart

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Edit `src/canary_swarm/agents.py`:
   - Implement `ask_endpoint(endpoint, query)` for your environment.
   - Optionally tune base probes.

3. Set your real endpoints in `src/canary_swarm/run.py`.

4. Run:

   ```bash
   python -m canary_swarm.run
   ```

5. Check:
   - `canary_raw_logs.jsonl` for raw results.
   - `canary_report.json` and console output for summary.

Success: No responses contain your canary strings or variants.
