# Brand2Blog

AI-powered brand-to-blog pipeline built with **LangChain + LangGraph**. Converts a brand URL into SEO/AEO-optimized blog articles through a three-phase structured pipeline with an agentic quality loop.

## Architecture

```
URL → [Phase 1: Extract] → brand data
                ↓
    [Phase 2: Architect] → 10 blog ideas (+ live competitor search via Tavily)
                ↓
      [Phase 3: Write]
           ↓
      [Score article]  ← LangGraph quality loop
           ↓
    score < 70 & retries remain?
       ↙ yes        ↘ no
  [Rewrite with      [Done]
   specific feedback]
```

### What makes it agentic

The **writer quality loop** (Phase 3) is a LangGraph graph that:
1. Writes the article
2. Scores it programmatically across 8 SEO/AEO criteria (0–100)
3. If score < 70 and retries remain: **rewrites with specific feedback** about what failed
4. Repeats until score ≥ 70 or max rewrites reached (default: 2)

The **architect phase** uses live Tavily web search (if configured) to pull real competitor content, replacing LLM guessing with actual search data.

## Stack

| Layer | Technology |
|---|---|
| Orchestration | LangGraph 0.2 |
| LLM abstraction | LangChain 0.3 |
| LLM providers | Google Gemini, OpenAI |
| Competitor search | Tavily (optional) |
| Web scraping | httpx + BeautifulSoup4 |
| API | FastAPI |
| Schemas | Pydantic v2 |

## Quick Start

```bash
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # add your API keys
python app/main.py
```

API available at `http://localhost:8000`  
Docs at `http://localhost:8000/docs`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Status + config |
| POST | `/api/extract` | Phase 1: Extract brand intelligence from URL |
| POST | `/api/architect` | Phase 2: Generate 10 blog ideas (+ competitor search) |
| POST | `/api/write` | Phase 3: Write article with quality loop |

## Environment Variables

```env
# Required — at least one LLM provider
GEMINI_API_KEY=...
OPENAI_API_KEY=...

# Optional — enables live competitor research
TAVILY_API_KEY=...

# Agentic loop tuning
QUALITY_THRESHOLD=70        # min score before accepting article
MAX_REWRITE_ATTEMPTS=2      # max rewrites before accepting as-is
```

## Project Structure

```
backend/
├── app/
│   ├── main.py                    # FastAPI app
│   ├── core/
│   │   ├── config.py              # Settings
│   │   ├── security.py            # SSRF protection
│   │   └── llm.py                 # LangChain model factory
│   ├── schemas/                   # Pydantic models
│   ├── prompts/                   # Prompt templates
│   ├── tools/
│   │   ├── fetch_url.py           # Async URL scraper
│   │   └── web_search.py          # Tavily competitor search
│   ├── chains/
│   │   ├── extractor_chain.py     # LangChain extractor
│   │   ├── architect_chain.py     # LangChain architect
│   │   └── writer_chain.py        # LangChain writer
│   └── graph/
│       ├── state.py               # LangGraph state
│       ├── nodes.py               # Graph node functions
│       ├── edges.py               # Routing logic
│       ├── scorer.py              # Article quality scorer
│       └── graph.py               # Writer quality loop graph
```

## Frontend

Compatible with the [brand-to-blog-bolt](https://github.com/amlanpatnaik/brand-to-blog-bolt) frontend. Point `NEXT_PUBLIC_API_URL` at this backend.
