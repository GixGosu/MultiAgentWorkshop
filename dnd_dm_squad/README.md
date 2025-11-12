# DnD DM Squad (LangGraph Starter)

Minimal LangGraph project for a 5-agent AI Dungeon Master team:

1. Orchestrator
2. Lore & Continuity
3. Rules & Encounters
4. Combat Balance
5. Narrator

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and set:

   - `OPENAI_API_KEY` or other provider key
   - `LLM_MODEL` (e.g. `gpt-4.1-mini`)

4. Run the CLI:

   ```bash
   python main.py
   ```

Type `exit` or `quit` to stop.

This starter is intentionally strict:
- Internal agents communicate via JSON.
- Narrator only uses upstream structured data.
- You can plug in custom tools (dice, DB, VTT) later without changing role contracts.
