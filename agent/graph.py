"""LangGraph ReAct agent wired to Gemini + travel tools.

Note: .env loading is the caller's responsibility (see main.py). load_dotenv()
must run BEFORE this module is imported, because tools/search.py instantiates
TavilySearch at module load and Pydantic reads TAVILY_API_KEY from os.environ
at that moment.
"""

import os

from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt.chat_agent_executor import create_react_agent

from .prompts import SYSTEM_PROMPT
from .tools import ALL_TOOLS


def build_agent():
    """Build and return a compiled LangGraph ReAct agent.

    Reads GOOGLE_API_KEY from the environment. The returned object supports
    .invoke({"messages": [...]}) and .stream(...).
    """
    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GOOGLE_API_KEY is not set. Copy .env.example to .env and fill it in."
        )

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.4,
        max_retries=2,
        google_api_key=api_key,
    )

    return create_react_agent(
        model=llm,
        tools=ALL_TOOLS,
        prompt=SYSTEM_PROMPT,
    )
