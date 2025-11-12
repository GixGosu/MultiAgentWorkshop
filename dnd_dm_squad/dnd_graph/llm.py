import os
from langchain_openai import ChatOpenAI

MODEL_ID = os.getenv("LLM_MODEL", "gpt-4.1-mini")

# Single shared model instance for all nodes.
llm = ChatOpenAI(model=MODEL_ID, temperature=0.7)
