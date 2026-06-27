# TravelPlannerAgent

A LangGraph + Gemini agent that plans budget-aware trips in India.

```bash
python main.py "Plan a 3-day trip to Goa under ₹20,000"
```

The agent reasons in a ReAct loop: it searches the web, looks up hotels,
checks distances between places, estimates a budget, and then writes a
day-by-day itinerary in Markdown.

## Architecture

```
User query ─▶ Gemini ─▶ tool_calls? ─▶ ToolNode ─▶ Gemini ─▶ … ─▶ Final Markdown
                            │
                            ├─ search_web      (Tavily, real)
                            ├─ find_hotels     (mocked)
                            ├─ get_distance    (mocked)
                            └─ estimate_budget (pure Python)
```

## Setup

```bash
cd travel-agent
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# edit .env and add your GOOGLE_API_KEY and TAVILY_API_KEY
```

Get keys:
- Gemini: https://aistudio.google.com/apikey
- Tavily: https://tavily.com (free tier: 1,000 searches/month)

## Run

```bash
python main.py "Plan a 3-day trip to Goa under ₹20,000"
python main.py "Weekend in Pondicherry for 2 people, ₹15000 total"
python main.py "5-day Himachal trek under ₹30000, vegetarian food only"
```

## Project layout

```
travel-agent/
├── main.py                  # CLI entrypoint
├── requirements.txt
├── .env.example
└── agent/
    ├── graph.py             # Builds the LangGraph ReAct agent
    ├── prompts.py           # System prompt
    └── tools/
        ├── search.py        # Tavily web search (real)
        ├── hotels.py        # Hotel lookup (mocked — swap with Amadeus/Booking)
        ├── maps.py          # Distance lookup (mocked — swap with Google Maps)
        └── budget.py        # Budget arithmetic (pure Python)
```

## Swapping mocks for real APIs

- `agent/tools/hotels.py` → replace `_MOCK_HOTELS` body with a call to
  [Amadeus Hotel Search](https://developers.amadeus.com/self-service/category/hotels)
  or Booking.com via [RapidAPI](https://rapidapi.com/apidojo/api/booking).
- `agent/tools/maps.py` → replace `_lookup` with the
  [Google Distance Matrix API](https://developers.google.com/maps/documentation/distance-matrix).

The tool signatures (`@tool` decorators) stay the same, so the agent doesn't
need to change.

## Known gotchas

1. **Gemini `MALFORMED_FUNCTION_CALL`** — Gemini occasionally returns invalid
   tool-call JSON and the ReAct loop ends silently. `max_retries=2` on the LLM
   mitigates most cases. See
   [langgraph#6574](https://github.com/langchain-ai/langgraph/issues/6574).
2. **Tavily rate limits** — free tier is 1,000 searches/month; the agent
   uses 2–4 searches per plan.
3. **₹ in Windows terminals** — run `chcp 65001` before invoking on cmd.exe.
