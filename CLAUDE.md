# Trip Planner Agent

A travel planning web app. Users sign up, create trips, and get itineraries planned by an AI agent. Sample trips are loaded as demo content.

## Key decisions

- **The agent calls tools** (such as place search) to plan trips, rather than only generating text.
- **An evaluation harness is a core feature.** 20-30 test cases and a script score the agent on tool choice, accuracy (are the places real?), speed, and cost. A results table compares at least two agent versions.
- **Target cost is $0.** Use free tiers, and ask before adding anything paid.

## Stack

- **Backend:** Python 3.12+, FastAPI
- **Database:** Postgres on Supabase or Neon (not decided yet)
- **Auth:** Supabase Auth
- **Places:** OpenStreetMap; a music API is optional
- **LLM:** Gemini or Groq free tier (not decided yet), with Ollama as a local fallback
- **Hosting:** Vercel and Render

## Build order

Finish each stage before starting the next.

1. Backend and database: `GET /health`, then `POST /trips` and `GET /trips`
2. Auth
3. External APIs
4. Agent
5. Evaluation harness
6. Frontend and deployment

## How to work with me

- Explain things concisely and in plain language. APIs, databases, and auth are new to me.
- Work in small steps. Don't build ahead of what I asked for.
- Draft with me, and leave room for my own voice in the README and other writing.
- Answer in chat, not in separate documents, unless I ask for a file.
- Be honest about limitations and don't oversell. If I push back, check the facts and don't just agree.

## Git

- Make small, frequent commits on feature branches, and merge through pull requests.
- Track work with GitHub Issues, a Projects board, and one Milestone per stage.
- This repo is public. Never commit secrets or personal details. Secrets go in `.env`, which must stay in `.gitignore`.
