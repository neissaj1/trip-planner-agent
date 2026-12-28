# Trip Planner Agent

A travel planning web app. Users sign up, create trips, and get itineraries planned by an AI agent. Sample trips are loaded as demo content.

## Key decisions

- **The agent calls tools** (such as place search) to plan trips, rather than only generating text.
- **An evaluation harness is a core feature.** 20-30 test cases and a script score the agent on tool choice, accuracy (are the places real?), speed, and cost. A results table compares at least two agent versions. Most test cases use Madrid, plus a few other cities to check that it works elsewhere.
- **Target cost is $0.** Use free tiers, and ask before adding anything paid.

## First version

Enter any city, number of days, interests, budget level, and pace. Get a day-by-day plan of places found in a real places source. Say what you'd change and why, and the app updates the plan and keeps those reasons in mind for the rest of the trip.

- **Music means places:** venues, record shops, and jazz bars.
- **Every place must be found in a real places source**, starting with OpenStreetMap. Leave out any that aren't. A match doesn't prove a place is still open, so tell people to check hours.
- **Label AI guesses as guesses**, such as "jazz", "touristy", or "quiet". OpenStreetMap often doesn't have this information.
- **Reasons apply to the whole trip** when they're about taste ("too touristy"), but only to one stop when they're about that place ("already been"). If it's unclear, ask.
- **Ask before changing other stops.** Change the stop the person mentioned, then offer to change similar ones.

**Later:** live shows, route checks, and taste profiles that carry across trips.

**Still open:** what budget changes in a plan, since OpenStreetMap rarely has prices.

## Stack

- **Backend:** Python 3.12+, FastAPI
- **Frontend:** React with Vite and TypeScript (I know JavaScript; TypeScript is new to me)
- **Database:** Postgres on Supabase's free plan. It allows 500 MB, pauses after about a week without activity, and has no automatic backups.
- **Auth:** Supabase Auth
- **Places:** the AI suggests places, and the app looks each one up live in OpenStreetMap through Nominatim, so it works for any city. Follow Nominatim's rules: at most 1 request per second across all users, save results in our database, no autocomplete, and credit OpenStreetMap. Don't use the public Overpass server as the app's backend; its rules discourage that. Keep the source easy to swap.
- **Possible backup for places:** Foursquare's free open dataset (FSQ OS Places), which we're allowed to store. It has closing dates, but no hours, ratings, or prices.
- **Music API:** optional
- **LLM:** Gemini or Groq free tier (not decided yet), with Ollama as a local fallback
- **Hosting:** Vercel and Render

## Backend notes

- **Database access:** the backend connects straight to Postgres as an admin role, so Supabase's row level security (RLS) doesn't limit it. Once there are accounts, the backend must make sure people can only see and change their own trips.
- **Database changes:** each one is a numbered SQL script in `db/`, run once by hand on Supabase.
- **Trip dates:** we don't store an end date. It's the start date plus the number of days, minus 1.
- **Tests:** run `python -m pytest`. They use a temporary table, so real trips are never touched.
- **Secrets:** don't open `.env` or print what's in it.
- **Supabase Auth emails:** the built-in email service only sends about 2 per hour, so plan sign-up testing around that.

## Build order

Finish each stage before starting the next.

1. Backend and database: `GET /health`, then `POST /trips` and `GET /trips`
2. Auth
3. External APIs
4. Agent: create a plan first, then add changes through chat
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
