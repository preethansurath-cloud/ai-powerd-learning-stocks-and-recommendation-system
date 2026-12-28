# InvestIQ — Smart Portfolio Intelligence

A stock portfolio system with a **Python (FastAPI) backend** as the core of the
project, and a React front end for the interface. All analytics, data handling
and business logic live in Python under [`backend/`](backend).

---

## Quick start

```bash
# 1. Python API (this is the important part)
python run.py

# 2. Front end (separate terminal)
npm install
npm run dev
```

Open http://localhost:5174/  ·  API docs at http://127.0.0.1:8010/docs

---

## Command-line app (pure Python)

Prefer the terminal? `cli.py` is a complete interface that talks straight to the
Python services — no server and no browser needed:

```bash
python cli.py              # colour menus (Windows Terminal recommended)
python cli.py --no-color   # plain output
```

It covers everything the website does: register / sign in, add and remove
holdings, portfolio overview, risk analysis, ranked recommendations with score
explanations, the health score, the what-if simulator, stock comparison, the
watchlist and journal, the lessons and quizzes, the risk-profile questionnaire,
account settings and the data-quality report.

---

## The Python project (main focus)

Everything below is Python. One command — `python run.py` — starts all of it.

```
run.py                     <- single entry point: starts the Python API
cli.py                     <- full terminal app (same services, no browser)
backend/
  app.py                   <- FastAPI app, creates the tables, wires routers
  config.py                <- settings (paths, session, dataset location)
  database.py              <- SQLite schema + connection helper
  schemas.py               <- request/response models (Pydantic validation)
  auth.py                  <- password hashing (bcrypt) + session helpers
  routes/                  <- HTTP endpoints, grouped by feature
    auth_routes.py           register / login / logout / me
    stock_routes.py          search, detail, history, compare
    portfolio_routes.py      holdings (add, list, remove)
    risk_routes.py           portfolio risk analysis
    recommendation_routes.py ranked picks + "explain this score"
    insights_routes.py       health score, data quality
    simulator_routes.py      what-if investment simulator
    watchlist_routes.py      tracked stocks
    journal_routes.py        automatic investment journal
    learning_routes.py       lessons, quizzes, progress
  services/                <- the real logic (pure, testable functions)
    market_math.py           returns, volatility, covariance, correlation
    portfolio_service.py     valuation, weighted-average cost, P/L
    risk_service.py          volatility, HHI, effective positions, alerts
    recommendation_service.py ranking + volatility cap per risk profile
    insights_service.py      portfolio health score + data quality
    simulator_service.py     what-if allocation analysis
    comparison_service.py    multi-stock comparison + correlation matrix
    watchlist_service.py     watchlist snapshots
    journal_service.py       journal entries
    risk_profile_service.py  risk questionnaire + scoring
    learning_service.py      lesson content + quiz grading
    stock_service.py         stock lookup / search
  utils/
    importer.py            <- loads dataset/*.csv into SQLite
tests/                     <- 61 pytest tests covering every feature
requirements.txt           <- Python dependencies
dataset/                   <- stocks.csv, symbols.csv (2017 daily prices)
```

### How the Python pieces fit together

`run.py` → `backend/app.py` → **routes** (validate input, call a **service**) →
**services** (do the maths on data from **database.py**) → return JSON.

Each service is plain functions with no web framework, so they are easy to read
and are covered directly by the tests.

### Core algorithms (all in Python)

| Feature | Where | What it does |
| --- | --- | --- |
| Portfolio valuation | `portfolio_service.py` | weighted-average cost, market value, unrealised P/L |
| Risk | `risk_service.py` | annualised volatility, HHI, effective positions, alerts |
| Health score | `insights_service.py` | 0–100 score from diversification, concentration, sector, volatility |
| Recommendations | `recommendation_service.py` | return-per-risk ranking with a volatility cap per risk profile |
| What-if simulator | `simulator_service.py` | hypothetical allocation risk, HHI and warnings |
| Comparison | `comparison_service.py` | multi-stock metrics + correlation matrix |

### Tests

```bash
python -m pytest -q      # 61 tests
```

---

## Front end (interface only)

React + Vite in `src/`. It only talks to the Python API over `/api`.
No business logic lives here.

### Deploying the website and Python API

Netlify serves the built React files; it does not start `run.py`. The Python
FastAPI service must be deployed separately before login can work on the live
site. `render.yaml` is a Render Blueprint for that API and its persistent SQLite
database. After deploying it, copy the API's HTTPS URL (for example,
`https://your-api.onrender.com`) into the Netlify environment variable
`STOCKSAGE_API_URL`, then trigger a fresh Netlify deploy. The build creates
`dist/_redirects` so requests to `/api/*` are proxied to the Python service and
the session cookie stays on the Netlify site origin.

For a local build, the proxy is omitted unless `STOCKSAGE_API_URL` is set. Local
development continues using the Vite proxy to `http://127.0.0.1:8010`.

## Dataset

`dataset/stocks.csv` — 2017 daily closes for 31 US tickers. Historical analysis
only; it is **not** live data or a forecast.
