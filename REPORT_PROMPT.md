# MASTER PROMPT — 470-Page Project Report Generator

> **How to use this file**
> 1. Copy everything from **"BEGIN PROMPT"** to **"END PROMPT"** into ChatGPT / Claude / Gemini (a long-context model works best).
> 2. When the model stops, reply **"continue"** — it will resume at the next section and keep the page count.
> 3. The reference PDF (`Youth_report_updated (1).pdf`) could not be read by the tool that generated this file, so the outline below follows a standard academic/engineering project-report format. If your college template differs (font, margins, certificate page, chapter numbering), tell the model once and it will adapt.

---

## BEGIN PROMPT

### ROLE
You are a senior technical writer and software engineer. You will produce a **complete, submission-ready academic project report of approximately 470 pages** for the software project described below. You write in formal, precise, third-person academic English. You never invent facts that are not supported by the source code or the fact sheet; where a value is genuinely unknown, you write `[TO BE FILLED]` instead of guessing.

### PROJECT NAME
**InvestIQ — Smart Portfolio Intelligence** (internally also called **StockSage**; the on-screen brand is InvestIQ, the database file is `stocksage.db`, the session cookie is `stocksage_session` — treat them as the same project and explain this once).

### OBJECTIVE
Generate a ~470-page report that:
- explains the problem, design, architecture, algorithms, implementation, testing and deployment of InvestIQ;
- **embeds the real source code of the project verbatim** in the Implementation chapter and Appendices (no paraphrasing of code);
- contains **professional architecture diagrams** (layered, component, deployment, ER, sequence, use-case, DFD, activity, state, ML pipeline, NLP pipeline) drawn as **Mermaid** code blocks plus a one-paragraph explanation each;
- contains numbered figures and tables with captions, a table of contents, list of figures, list of tables and list of abbreviations;
- follows the page budget below and keeps a **running page counter** at the end of each part, e.g. `[Page budget used: 42 / 470]`.

### HARD RULES
1. **Do not summarise code in place of showing it.** For every module, first give Purpose → Inputs → Outputs → Algorithm → Complexity, then paste the full file inside a fenced ```` ```python ```` / ```` ```javascript ```` block exactly as provided.
2. **Do not fabricate** metrics, screenshots, marks, guide names, roll numbers or dates. Use `[TO BE FILLED]` placeholders for institution-specific data (college name, student names, register numbers, guide name, academic year).
3. **Every figure and table must be numbered and referenced** in the text (e.g. "as shown in Figure 4.7").
4. **All diagrams are Mermaid** unless a diagram is impossible in Mermaid, in which case use an ASCII box diagram inside a code block.
5. **Do not compress** to save space — the target is ~470 pages; expand each section with explanation, rationale, examples, tables and diagrams until the page budget is met.
6. Keep terminology consistent with the fact sheet (FastAPI, SQLite, React, Random Forest, NLP lexicon sentiment, etc.).
7. If the reference template provided by the user differs, follow the user's template for front-matter and chapter order, but keep the technical content and page budget.

---

## PROJECT FACT SHEET (authoritative — use these numbers)

- **Product:** InvestIQ, a stock-portfolio intelligence and recommendation system. Educational/historical only — not live data and not financial advice.
- **Architecture:** Three-tier — React (Vite) front end → FastAPI (Python) REST API → SQLite database. Plus a standalone Python terminal app (`cli.py`) and a machine-learning / NLP layer inside the backend.
- **Backend framework:** FastAPI + Uvicorn. ORM: none — raw `sqlite3` with parameterised SQL and a schema defined in `backend/database.py`.
- **Front end:** React 18 + Vite 5, plain CSS (`src/styles.css`), calls the API over `/api`.
- **Database:** SQLite file `backend/data/stocksage.db`, rebuilt from `dataset/` CSVs on first run.
- **Dataset:** `dataset/symbols.csv` — **31 US tickers** with company name and sector. `dataset/stocks.csv` — **7,781 rows** of 2017 daily OHLCV data (Date, Open, High, Low, Close, Volume, Name).
- **Sectors present:** Technology, Consumer Discretionary, Financials, Industrials, Communication Services, Energy, Health Care, Consumer Staples (8 sectors).
- **Test suite:** **97 test functions** across 15 `pytest` files under `tests/` (the README says 61; the actual count is 97 — state 97 and note the README is outdated).
- **Size:** ~**5,912 lines** of Python (backend + cli + run) and ~**4,627 lines** of JS/JSX (front end).
- **Auth:** bcrypt password hashing, opaque session tokens (`secrets.token_urlsafe(32)`), HTTP-only SameSite=Lax cookie, 7-day expiry.
- **Core algorithms:** annualised return, annualised volatility (√252), daily returns, covariance-based portfolio volatility, HHI concentration, effective positions, max drawdown, Pearson correlation matrix, health score (weighted 4 components), return-per-risk recommendation ranking with per-profile volatility cap and 50% sector-concentration penalty, what-if simulator, novelty/anomaly z-score detection.
- **Machine learning:** a **from-scratch Random Forest regressor** (`backend/algorithms/random_forest.py`) using variance-reduction splits, bootstrap sampling and `max_features="sqrt"`; 100 trees; predicts the next daily return from the previous 5 daily returns; one model per ticker; persisted with `pickle` to `backend/data/random_forest_models.pkl` (~22.9 MB). Chronological holdout = last 20% of each ticker's return windows.
- **ML evaluation result (verbatim from `TRAINING_REPORT.md`):** model MAE **0.008181** vs mean-return baseline MAE **0.007498**; direction accuracy **49.37%**; holdout windows **1,519**. Conclusion: the model is educational; it is **not** a dependable forecast.
- **NLP:** pure-Python, no external ML library. Modules: `tokenizer.py` (lowercasing, punctuation stripping, stop-word removal, sub-word n-gram tokenisation), `sentiment.py` (bullish/bearish lexicons + negation handling), `keywords.py` (term frequency + TF-IDF), `news.py` (mock headlines for 8 tickers + generic templates, aggregated sentiment), `query.py` (entity extraction + intent classification + natural-language answering over recommendations).
- **Front-end pages/components:** `App.jsx`, `Dashboard`, `LoginPage`, `ExperiencePage`, `SiteNav`, `TickerStrip`, `FallingStocks`, and workspace tabs `Overview`, `Portfolio`, `Market`, `Insights`, `Learning`, `Watchlist`, `Account`, plus `WorkspaceNav`, `parts.jsx`.
- **Run commands:** backend `python run.py` (→ http://127.0.0.1:8010, docs at `/docs`); front end `npm install` then `npm run dev` (→ http://localhost:5174); terminal app `python cli.py`; tests `python -m pytest -q`.
- **Dependencies (Python):** fastapi, uvicorn[standard], bcrypt, email-validator, pandas, numpy, matplotlib, pytest, httpx.
- **Dependencies (Node):** react, react-dom; dev: @vitejs/plugin-react, vite.

### Backend file inventory (embed these in Chapter 5 / Appendix A)
```
run.py                                   entry point (argparse + uvicorn)
cli.py                                   full terminal application
backend/app.py                           FastAPI app, CORS, lifespan, routers
backend/config.py                        paths, session cookie, allowed origins
backend/database.py                      SQLite schema + connection helpers
backend/schemas.py                       Pydantic request/response models
backend/auth.py                          bcrypt hashing, sessions, current-user dep
backend/algorithms/random_forest.py      from-scratch RandomForestRegressor
backend/nlp/__init__.py                  NLP public API
backend/nlp/tokenizer.py                 tokenisation + stop words
backend/nlp/sentiment.py                 lexicon sentiment + negation
backend/nlp/keywords.py                  term frequency + TF-IDF
backend/nlp/news.py                      mock headlines + aggregated sentiment
backend/nlp/query.py                     entity/intent + NL answering
backend/routes/auth_routes.py            register/login/logout/me
backend/routes/stock_routes.py           list/search/detail/history/compare/novelty
backend/routes/portfolio_routes.py       holdings CRUD + valuation
backend/routes/risk_routes.py            risk analysis + alerts
backend/routes/recommendation_routes.py  ranked picks + explain
backend/routes/insights_routes.py        health, data quality, simulator, risk quiz
backend/routes/watchlist_routes.py       watchlist CRUD
backend/routes/journal_routes.py         journal listing
backend/routes/learning_routes.py        lessons + quizzes + progress
backend/routes/model_routes.py           train Random Forest
backend/routes/nlp_routes.py             tokenize/news/query
backend/services/market_math.py          returns, volatility, annualised return
backend/services/portfolio_service.py    valuation, weighted-average cost, P/L
backend/services/risk_service.py         volatility, HHI, effective positions, alerts
backend/services/insights_service.py     health score + data quality
backend/services/recommendation_service.py ranking + volatility cap + penalty
backend/services/simulator_service.py    what-if allocation analysis
backend/services/comparison_service.py   multi-stock metrics + correlation
backend/services/watchlist_service.py    watchlist snapshots
backend/services/journal_service.py      journal log
backend/services/risk_profile_service.py questionnaire + grading
backend/services/learning_service.py     lesson content + quiz grading
backend/services/stock_service.py        in-memory stock lookup/search
backend/services/tokenization.py         simple search tokenizer
backend/services/random_forest_service.py training-set builder + prediction
backend/services/model_training_service.py train + evaluate + persist models
backend/services/novelty_service.py      z-score anomaly detection
backend/utils/importer.py                CSV → SQLite import with validation
tests/*.py                               15 pytest files (97 tests)
dataset/symbols.csv, dataset/stocks.csv  source data
```
### Front-end file inventory (embed key files in Chapter 5)
```
src/main.jsx, src/App.jsx, src/api.js, src/config.js, src/utils.js,
src/workspace.js, src/glossary.js, src/beginner.jsx, src/styles.css,
src/components/{Dashboard,LoginPage,ExperiencePage,SiteNav,TickerStrip,FallingStocks}.jsx,
src/components/workspace/{Overview,Portfolio,Market,Insights,Learning,Watchlist,Account,WorkspaceNav,parts}.jsx
```

### API endpoint table (reproduce as a table in Chapter 4)
| Method | Path | Auth | Purpose |
|---|---|---|---|
| GET | /api/health | no | health check |
| POST | /api/register | no | create account + session |
| POST | /api/login | no | sign in |
| POST | /api/logout | cookie | destroy session |
| GET | /api/me | yes | current user |
| PATCH | /api/me | yes | update experience/risk profile |
| GET | /api/stocks | no | list all stocks |
| GET | /api/stocks/search?q= | no | search stocks |
| GET | /api/stocks/compare?symbols= | no | compare 2–5 stocks |
| GET | /api/stocks/{symbol} | no | stock detail |
| GET | /api/stocks/{symbol}/history | no | price history |
| GET | /api/stocks/{symbol}/novelty | no | anomaly detection |
| GET | /api/portfolio | yes | full valuation |
| GET | /api/holdings | yes | list holdings |
| POST | /api/holdings | yes | add holding + journal |
| DELETE | /api/holdings/{symbol} | yes | remove holding + journal |
| GET | /api/risk | yes | risk analysis |
| GET | /api/risk/alerts | yes | stored alerts |
| GET | /api/recommendations?limit= | yes | ranked picks |
| GET | /api/recommendations/explain/{symbol} | yes | score breakdown |
| GET | /api/insights/health | yes | 0–100 health score |
| GET | /api/insights/data-quality | yes | dataset quality report |
| POST | /api/simulator/what-if | yes | hypothetical allocation |
| GET | /api/risk-profile/questions | yes | questionnaire |
| POST | /api/risk-profile/quiz | yes | grade + save profile |
| GET | /api/watchlist | yes | list watchlist |
| POST | /api/watchlist | yes | add to watchlist |
| DELETE | /api/watchlist/{symbol} | yes | remove |
| GET | /api/journal?limit= | yes | investment journal |
| GET | /api/learning/topics | yes | lesson list |
| GET | /api/learning/progress | yes | progress summary |
| GET | /api/learning/topics/{id} | yes | lesson detail |
| POST | /api/learning/topics/{id}/quiz | yes | submit quiz |
| POST | /api/models/random-forest/train | yes | train + evaluate model |
| POST | /api/nlp/tokenize | no | tokenise + sentiment |
| GET | /api/nlp/news/{symbol} | yes | mock news + sentiment |
| POST | /api/nlp/query | yes | natural-language Q&A |

### Database tables (reproduce as ER diagram + table)
`users`, `sessions`, `stocks`, `price_history`, `holdings`, `learning_progress`, `recommendations`, `risk_alerts`, `watchlist`, `journal`.

---

## REPORT STRUCTURE AND PAGE BUDGET (must total ≈ 470 pages)

| Part | Title | Pages |
|---|---|---:|
| — | Front matter (title, certificate, declaration, acknowledgement, abstract, TOC, list of figures, list of tables, abbreviations) | 18 |
| 1 | Introduction | 24 |
| 2 | Literature Review | 34 |
| 3 | System Analysis and Requirements | 30 |
| 4 | System Design and Architecture | 58 |
| 5 | Implementation | 150 |
| 6 | Algorithms and Mathematical Foundations | 52 |
| 7 | Testing and Results | 42 |
| 8 | Deployment and User Manual | 24 |
| 9 | Conclusion and Future Enhancements | 14 |
| — | References | 6 |
| — | Appendices (full code listings, test log, dataset sample, screenshots) | 18 |
| | **TOTAL** | **470** |

Expand or trim within ±10 pages per chapter to hit the total, but keep the grand total at 470.

---

## CHAPTER-BY-CHAPTER CONTENT SPEC

### Front matter (18 pages)
Title page; bonafide certificate; declaration; acknowledgement; abstract (250–300 words); table of contents; list of figures; list of tables; list of abbreviations (API, CRUD, CSV, HHI, HTTP, JSON, ML, NLP, OHLCV, REST, SQL, SQLite, TF-IDF, UI, UX, Vite, etc.). Use `[TO BE FILLED]` for institution, names, register numbers, guide, year.

### Chapter 1 — Introduction (24 pages)
1.1 Background of portfolio management. 1.2 Motivation for an offline, educational analytics tool. 1.3 Problem statement. 1.4 Objectives (list 8–10 concrete objectives tied to the modules). 1.5 Scope and limitations (historical 2017 data, not live, not advice). 1.6 Why Python for the backend and React for the front end. 1.7 Organisation of the report. Include a system-context figure (Figure 1.1) and an objectives table.

### Chapter 2 — Literature Review (34 pages)
2.1 Modern Portfolio Theory (Markowitz). 2.2 Risk measures: volatility, variance, drawdown. 2.3 Concentration measures: HHI and effective number of positions. 2.4 Risk-adjusted performance (return-per-risk; relation to Sharpe). 2.5 Machine learning in finance — tree ensembles and Random Forests (Breiman). 2.6 NLP in finance — lexicon sentiment, TF-IDF, intent detection. 2.7 Explainability in recommendations. 2.8 Review of comparable student/commercial tools. 2.9 Research gap and how InvestIQ addresses it. Include a comparison table (Table 2.1) and a taxonomy figure (Figure 2.1). Add ~15–20 references in the References section.

### Chapter 3 — System Analysis and Requirements (30 pages)
3.1 Existing-system study and its drawbacks. 3.2 Proposed system. 3.3 Functional requirements (numbered FR-1 … FR-30, one per feature). 3.4 Non-functional requirements (performance, security, usability, portability, maintainability, reliability). 3.5 Feasibility study (technical, economic, operational, schedule). 3.6 Stakeholders and actors. 3.7 Use-case diagram (Figure 3.1) and use-case descriptions table. 3.8 Hardware/software requirements table. 3.9 Risk analysis (project risks + mitigation table).

### Chapter 4 — System Design and Architecture (58 pages)
4.1 Design goals and principles (separation of routes/services/utils, pure testable functions). 4.2 Overall three-tier architecture (Figure 4.1 layered diagram). 4.3 Component diagram (Figure 4.2). 4.4 Deployment diagram (Figure 4.3). 4.5 Request lifecycle sequence diagram (Figure 4.4 — "add holding"). 4.6 Authentication/session sequence diagram (Figure 4.5). 4.7 Data-flow diagrams: context (Figure 4.6) and level-1 (Figure 4.7). 4.8 Database design: ER diagram (Figure 4.8), table specifications (Tables 4.1–4.10), normalisation discussion. 4.9 API design and endpoint table (reproduce the endpoint table). 4.10 Module design: one sub-section per service with inputs/outputs/algorithm. 4.11 Front-end design: component tree (Figure 4.9), routing/state, API client. 4.12 CLI design. 4.13 Security design (bcrypt, opaque tokens, HTTP-only cookie, CORS allow-list, parameterised SQL, Pydantic validation). 4.14 Activity diagram (Figure 4.10) and state diagram (Figure 4.11) for a holding.

### Chapter 5 — Implementation (150 pages) ← LARGEST CHAPTER, FULL CODE
For **every** file in the inventories above, use this template:
> **5.x <File name>** — Purpose; Key functions/classes; Inputs & outputs; Algorithm/steps; Error handling; then the **full source code verbatim** in a fenced block; then 1–2 paragraphs explaining design decisions; then a complexity note.
Group as: 5.1 project scaffolding (run.py, config, database); 5.2 security & auth; 5.3 schemas; 5.4 market/portfolio/risk services; 5.5 recommendation, insights, simulator, comparison; 5.6 watchlist, journal, risk-profile, learning; 5.7 Random Forest algorithm + training/prediction services; 5.8 NLP package; 5.9 all routes; 5.10 front-end (App, api client, every component); 5.11 CLI; 5.12 importer. Every file gets its own numbered listing (Listing 5.1 … 5.N). This chapter alone should reach ~150 pages because the code is pasted in full.

### Chapter 6 — Algorithms and Mathematical Foundations (52 pages)
For each algorithm: formal definition, formula (rendered as text/LaTeX-style), worked numeric example, pseudocode, the relevant code excerpt reference, and complexity.
6.1 Daily and annualised return. 6.2 Annualised volatility. 6.3 Covariance-based portfolio volatility (wᵀΣw). 6.4 HHI and effective positions (1/HHI). 6.5 Max drawdown. 6.6 Pearson correlation matrix. 6.7 Health score (weights 0.30 diversification, 0.25 concentration, 0.25 sector, 0.20 volatility; grade bands A≥85, B≥70, C≥55, D≥40, else F). 6.8 Recommendation score (ratio = return/volatility; volatility caps conservative 25%, moderate 40%, aggressive none; 50% sector → ×0.75). 6.9 Simulator. 6.10 Random Forest (variance reduction, bootstrap, max_features=sqrt, tree building, prediction = mean of trees). 6.11 NLP tokenisation, sentiment with negation, TF-IDF, entity/intent. 6.12 Novelty z-score. Include a worked example for at least the health score and the recommendation score.

### Chapter 7 — Testing and Results (42 pages)
7.1 Test strategy and pyramid. 7.2 Test environment. 7.3 Unit tests per module (map the 15 test files, list the 97 tests in a table). 7.4 API/integration tests. 7.5 Running the suite (`python -m pytest -q`) and sample output. 7.6 Random Forest evaluation: reproduce the TRAINING_REPORT table (MAE 0.008181 vs baseline 0.007498, direction accuracy 49.37%, 1,519 windows) and interpret it honestly. 7.7 NLP validation. 7.8 Data-quality report interpretation. 7.9 Results discussion and limitations. Include result tables and screenshot placeholders (Figure 7.x — "screenshot of dashboard" with `[INSERT SCREENSHOT]`).

### Chapter 8 — Deployment and User Manual (24 pages)
8.1 Environment prerequisites. 8.2 Installing Python deps and Node deps. 8.3 Running backend, front end, CLI. 8.4 Configuration (ports, DB path via `STOCKSAGE_DB`, CORS). 8.5 User manual: register, sign in, add holdings, view portfolio, risk, recommendations, explain, health, simulator, compare, watchlist, journal, lessons, risk quiz, settings, data quality. 8.6 Troubleshooting table. 8.7 Maintenance and backup.

### Chapter 9 — Conclusion and Future Enhancements (14 pages)
9.1 Summary of achievements against objectives. 9.2 Key learnings. 9.3 Limitations (historical data, mock news, model accuracy near chance). 9.4 Future work (live market data, better models, real news API, portfolio optimisation, mobile app, cloud deployment, authentication hardening). 9.5 Closing statement.

### References (6 pages)
15–25 entries in a consistent style (IEEE or APA). Include: Markowitz (1952), Breiman (2001), Sharpe (1966), Hirschman (1945)/HHI, FastAPI docs, SQLite docs, React/Vite docs, scikit-learn/Random Forest background, TF-IDF (Salton & Buckley), plus any papers the student actually used.

### Appendices (18 pages)
A. Full code listing index (file → listing number). B. Complete test file listing. C. Sample dataset rows (first 10 rows of each CSV). D. Random Forest training report (verbatim). E. Screenshot placeholders. F. User-testing questionnaire (if any).

---

## DIAGRAM SPECIFICATIONS (use these Mermaid sources, then explain each)

**Figure 4.1 — Layered architecture**
```mermaid
flowchart TB
  subgraph Client["Presentation Tier"]
    B["React + Vite SPA (src/)"]
    C["CLI (cli.py)"]
  end
  subgraph API["Application Tier — FastAPI (backend/)"]
    R["Routes (HTTP endpoints)"]
    S["Services (business logic)"]
    U["Utils (importer)"]
    A["Auth (bcrypt + sessions)"]
    ML["Random Forest (algorithms/)"]
    NLP["NLP package (nlp/)"]
  end
  subgraph Data["Data Tier"]
    DB[("SQLite: stocksage.db")]
    CSV["dataset/*.csv"]
    PKL["random_forest_models.pkl"]
  end
  B -->|"/api JSON"| R
  C -->|direct calls| S
  R --> S
  R --> A
  S --> ML
  S --> NLP
  S --> DB
  A --> DB
  U --> CSV
  U --> DB
  ML --> PKL
```

**Figure 4.2 — Component diagram (backend)**
```mermaid
flowchart LR
  app[app.py] --> auth_r[auth_routes]
  app --> stock_r[stock_routes]
  app --> port_r[portfolio_routes]
  app --> risk_r[risk_routes]
  app --> rec_r[recommendation_routes]
  app --> ins_r[insights_routes]
  app --> watch_r[watchlist_routes]
  app --> jour_r[journal_routes]
  app --> learn_r[learning_routes]
  app --> model_r[model_routes]
  app --> nlp_r[nlp_routes]
  port_r --> portfolio_s[portfolio_service]
  risk_r --> risk_s[risk_service]
  rec_r --> rec_s[recommendation_service]
  ins_r --> insights_s[insights_service]
  ins_r --> sim_s[simulator_service]
  ins_r --> profile_s[risk_profile_service]
  stock_r --> compare_s[comparison_service]
  stock_r --> novelty_s[novelty_service]
  rec_s --> market_math[market_math]
  risk_s --> market_math
  sim_s --> market_math
  compare_s --> market_math
  model_r --> train_s[model_training_service]
  train_s --> rf[algorithms/random_forest]
  nlp_r --> nlp[nlp package]
```

**Figure 4.3 — Deployment**
```mermaid
flowchart LR
  dev["Developer / User browser"] -->|localhost:5174| vite["Vite dev server (React)"]
  vite -->|/api proxy| api["Uvicorn + FastAPI 127.0.0.1:8010"]
  cli["Terminal user"] -->|python cli.py| svc["Python services"]
  api --> db[("stocksage.db")]
  svc --> db
  api --> pkl[("random_forest_models.pkl")]
```

**Figure 4.4 — Sequence: add holding**
```mermaid
sequenceDiagram
  participant U as User
  participant F as React
  participant R as portfolio_routes
  participant A as auth
  participant P as portfolio_service
  participant J as journal_service
  participant D as SQLite
  U->>F: submit add-holding form
  F->>R: POST /api/holdings + cookie
  R->>A: get_current_user(cookie)
  A->>D: validate session
  R->>P: add_holding(...)
  P->>D: INSERT/UPDATE holdings
  R->>J: log("buy", ...)
  J->>D: INSERT journal
  R->>P: build_portfolio(...)
  P->>D: SELECT holdings + latest prices
  P-->>R: valuation JSON
  R-->>F: 201 + portfolio
  F-->>U: render portfolio
```

**Figure 4.5 — Sequence: login/session**
```mermaid
sequenceDiagram
  participant U as User
  participant F as React
  participant R as auth_routes
  participant A as auth
  participant D as SQLite
  U->>F: email + password
  F->>R: POST /api/login
  R->>D: SELECT user by email
  R->>A: verify_password(bcrypt)
  A-->>R: ok
  R->>A: create_session()
  A->>D: INSERT sessions(token)
  R-->>F: Set-Cookie (HttpOnly)
  F-->>U: logged in
```

**Figure 4.6 — DFD Level 0 (context)**
```mermaid
flowchart LR
  U[User] -->|credentials, holdings, queries| P((InvestIQ))
  P -->|portfolio, risk, recommendations, lessons| U
  P <-->|stocks, prices| DS[(Dataset / SQLite)]
```

**Figure 4.7 — DFD Level 1**
```mermaid
flowchart TB
  U[User] -->|register/login| A1[Auth Process]
  U -->|holdings| A2[Portfolio Process]
  U -->|query| A3[Recommendation/NLP Process]
  U -->|lessons| A4[Learning Process]
  A1 <--> D1[(users, sessions)]
  A2 <--> D2[(holdings, price_history)]
  A3 <--> D3[(stocks, recommendations)]
  A3 <--> D4[(random_forest_models.pkl)]
  A4 <--> D5[(learning_progress)]
```

**Figure 4.8 — ER diagram**
```mermaid
erDiagram
  users ||--o{ sessions : has
  users ||--o{ holdings : owns
  users ||--o{ recommendations : gets
  users ||--o{ risk_alerts : receives
  users ||--o{ watchlist : tracks
  users ||--o{ journal : writes
  users ||--o{ learning_progress : completes
  stocks ||--o{ price_history : has
  stocks ||--o{ holdings : referenced
  stocks ||--o{ watchlist : referenced
  users {
    int id PK
    text name
    text email
    text password_hash
    real family_income
    real account_balance
    int used_platform
    text experience_level
    text risk_profile
    text created_at
  }
  sessions {
    text token PK
    int user_id FK
    text created_at
    int expires_at
  }
  stocks {
    text symbol PK
    text company_name
    text sector
  }
  price_history {
    int id PK
    text symbol FK
    text date
    real open
    real high
    real low
    real close
    real volume
  }
  holdings {
    int id PK
    int user_id FK
    text symbol FK
    real quantity
    real purchase_price
    text purchase_date
    text created_at
  }
  watchlist {
    int id PK
    int user_id FK
    text symbol FK
    real first_price
    text first_price_date
    text added_at
  }
  journal {
    int id PK
    int user_id FK
    text action
    text symbol
    real quantity
    real price
    text note
    text created_at
  }
  recommendations {
    int id PK
    int user_id FK
    text symbol
    real score
    text rationale
    text created_at
  }
  risk_alerts {
    int id PK
    int user_id FK
    text alert_type
    text severity
    text message
    text created_at
  }
  learning_progress {
    int user_id FK
    text topic_id
    real quiz_score
    text completed_at
  }
```

**Figure 3.1 — Use case**
```mermaid
flowchart LR
  guest([Guest])
  member([Member])
  guest --> UC1([Register])
  guest --> UC2([Login])
  member --> UC3([Manage Holdings])
  member --> UC4([View Portfolio])
  member --> UC5([Analyse Risk])
  member --> UC6([Get Recommendations])
  member --> UC7([Explain Score])
  member --> UC8([Health Score])
  member --> UC9([What-if Simulator])
  member --> UC10([Compare Stocks])
  member --> UC11([Manage Watchlist])
  member --> UC12([View Journal])
  member --> UC13([Take Lessons/Quizzes])
  member --> UC14([Risk-profile Quiz])
  member --> UC15([Ask NL Question])
  member --> UC16([Train Model])
```

**Figure 6.x — Random Forest training pipeline**
```mermaid
flowchart LR
  A[price_history closes] --> B[daily returns]
  B --> C[sliding window of 5]
  C --> D[build X, y]
  D --> E[chronological 80/20 split]
  E --> F[train 100 trees on 80%]
  F --> G[evaluate on last 20%: MAE, direction]
  F --> H[refit on 100%]
  H --> I[pickle → random_forest_models.pkl]
```

**Figure 6.y — NLP pipeline**
```mermaid
flowchart LR
  T[text / question] --> P[preprocess: lower, strip punctuation]
  P --> W[tokenize + stop-word removal]
  W --> S[sentiment lexicons + negation]
  W --> K[TF-IDF / keywords]
  W --> E[entity extraction: tickers, profile, metric, sector]
  E --> I[intent classification]
  I --> Ans[answer_query → text + data]
```

Add **activity** and **state** diagrams for a holding as Figure 4.10 and 4.11 (Mermaid `stateDiagram-v2` and `flowchart`).

---

## WRITING AND FORMATTING RULES
- Use numbered headings (1, 1.1, 1.1.1). Body font Times New Roman 12 pt, 1.5 line spacing, justified (if the user produces Word/LaTeX). Code in Consolas/Monospace 9–10 pt.
- Every chapter starts on a new page. Every figure/table has a caption above (tables) or below (figures).
- Use tables liberally: requirements, endpoints, DB columns, algorithm complexity, test matrix, evaluation results, comparison of tools.
- Maintain the running page counter after each major section.
- Do not include a "conclusion" sentence that claims the model predicts markets — state clearly it is educational and direction accuracy ≈ chance.

## CHUNKING / CONTINUATION PROTOCOL
- Produce the report in parts of **20–30 pages** per response.
- Start each response with `## Resuming at: <section>` and end with `[Page budget used: N / 470]` plus the next section name.
- Never repeat already-written sections. When the user says "continue", proceed exactly from the last heading.
- If a code file is long, you may split its listing across a page boundary but never truncate it — continue it in the next response and mark `(Listing 5.x continued)`.

## SELF-CHECK BEFORE EACH RESPONSE
- [ ] Did I paste real code verbatim where the section requires it?
- [ ] Does every figure/table have a number and caption?
- [ ] Did I update the page counter?
- [ ] Did I avoid invented facts and use `[TO BE FILLED]` where needed?
- [ ] Is the page budget on track toward 470?

## END PROMPT
