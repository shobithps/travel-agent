"""CLI entrypoint for TravelPlannerAgent.

Usage:
    python main.py "Plan a 3-day trip to Goa under ₹20,000"
"""

import sys

from dotenv import load_dotenv

load_dotenv()

from rich.console import Console
from rich.markdown import Markdown

from agent.graph import build_agent

console = Console()


def _to_text(content) -> str:
    """Normalise LangChain message content to a plain string.

    Gemini sometimes returns content as a list of content blocks
    (e.g. [{"type": "text", "text": "..."}, ...]) instead of a string.
    Rich.Markdown only accepts strings, so flatten it.
    """
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts: list[str] = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                parts.append(block.get("text") or block.get("content") or "")
        return "".join(parts)
    return str(content)


def main() -> None:
    if len(sys.argv) < 2:
        console.print(
            '[red]Usage:[/red] python main.py "Plan a 3-day trip to Goa under \u20b920,000"'
        )
        sys.exit(1)

    query = " ".join(sys.argv[1:])

    try:
        agent = build_agent()
    except RuntimeError as e:
        console.print(f"[red]Config error:[/red] {e}")
        sys.exit(1)

    console.rule("[bold cyan]TravelPlannerAgent")
    console.print(f"[dim]Query:[/dim] {query}\n")

    final_state = None
    try:
        for event in agent.stream(
            {"messages": [("user", query)]},
            config={"recursion_limit": 25},
            stream_mode="values",
        ):
            msg = event["messages"][-1]
            if msg.type == "ai" and getattr(msg, "tool_calls", None):
                for tc in msg.tool_calls:
                    console.print(
                        f"[yellow]→ tool[/yellow] [bold]{tc['name']}[/bold]({tc['args']})"
                    )
            elif msg.type == "tool":
                preview = _to_text(msg.content)[:140].replace("\n", " ")
                console.print(f"[green]← {msg.name}[/green] {preview}…")
            final_state = event
    except KeyboardInterrupt:
        console.print("\n[yellow]Interrupted by user.[/yellow]")
        sys.exit(130)

    if final_state is None:
        console.print("[red]Agent produced no output.[/red]")
        sys.exit(1)

    console.rule("[bold green]Final Itinerary")
    console.print(Markdown(_to_text(final_state["messages"][-1].content)))


if __name__ == "__main__":
    main()
