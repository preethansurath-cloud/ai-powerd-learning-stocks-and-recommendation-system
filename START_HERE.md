# START HERE

A plain-English guide to this project. If you are new to coding, read this from
top to bottom. Nothing here assumes you already understand the project.

---

## 1. What is this project?

It is a **stock portfolio app**. With it you can:

- create an account and sign in,
- add the stocks you own (your "portfolio"),
- see what your portfolio is worth today,
- see how risky it is,
- get suggestions of other stocks you could look at,
- take short investing lessons and quizzes.

It ships with a **2017 price dataset**, so everything works offline with no
internet and no real money. It is for **learning only** — the numbers are
historical, not a prediction and not financial advice.

---

## 2. The big picture: two halves

The project has two halves that talk to each other.

1. **The Python "brain" (backend)** — does all the real work: saving your data,
   doing the maths, judging risk, choosing recommendations.
2. **The website "face" (frontend)** — the pages you see and click in a browser.
   It only *shows* what the brain calculates. It does no maths itself.

There is also a **bonus third way to use the brain**: a terminal app (`cli.py`)
that does everything in a text window, with no browser at all.

```
                    YOU
                     |
        +------------+-------------+
        |                          |
   Browser (src/)            Terminal (cli.py)
        |                          |
        +-------> Python brain <---+
                  (backend/)
```

---

## 3. The folders and files

| Path | What it is | Beginner note |
| --- | --- | --- |
| `backend/` | The Python brain. **Most important folder.** | All the real logic lives here. |
| `backend/services/` | The actual calculations. | This is where the "clever" code is. |
| `backend/routes/` | The web addresses (URLs) the site can call. | One file per topic (login, stocks, risk...). |
| `backend/database.py` | Talks to the saved data. | Users, holdings, etc. are stored here. |
| `backend/app.py` | Wires everything together and starts the API. | The "front door" of the brain. |
| `dataset/` | Two CSV spreadsheets of 2017 stock prices. | The source of every price number. |
| `src/` | The website (React). | Pages, buttons, colours. |
| `tests/` | Automatic checks that the code works. | Run them to prove nothing is broken. |
| `run.py` | Starts the Python brain. | Run `python run.py`. |
| `cli.py` | The terminal version of the whole app. | Run `python cli.py`. |
| `README.md` | Short project summary. | The quick reference. |
| `START_HERE.md` | This file. | The long, friendly explanation. |
| `requirements.txt` | The Python packages the project needs. | Install with `pip install -r requirements.txt`. |
| `package.json` | The website packages the project needs. | Install with `npm install`. |
| `.vscode/` | Ready-made run/debug buttons for VS Code. | Optional but handy. |

> Ignore any `__pycache__/`, `dist/`, `node_modules/`, `.venv/` folders and
> `*.log` files — they are created automatically and are not part of the code.

---

## 4. The files that matter most

If you only read a few files, read these. They are listed from "simplest" to
"deepest".

### `run.py` (project root)
The single command that starts the Python brain. It just tells the computer to
run `backend/app.py` with a tool called Uvicorn. Start here if you want to see
how a small, clean Python script looks.

### `backend/app.py`
The "front door". It creates the app, connects all the web addresses, and has a
tiny health check at `/api/health` so you can test that it is alive.

### `backend/database.py`
Creates and reads the saved data. The data lives in a single file:
`backend/data/stocksage.db` (an SQLite database — think of it as one spreadsheet
file). This file is rebuilt from `dataset/` the first time you run the app.

### `backend/services/*.py` (the interesting part)
Each file is one job, written as plain functions with no website code in them,
so they are easy to read and test:

| Service file | Its one job |
| --- | --- |
| `market_math.py` | The basic number crunching: returns, volatility, correlation. |
| `portfolio_service.py` | Works out what your holdings are worth and your profit/loss. |
| `risk_service.py` | Measures how risky your portfolio is. |
| `recommendation_service.py` | Ranks stocks and suggests them. |
| `insights_service.py` | Gives your portfolio a 0–100 health score. |
| `simulator_service.py` | "What if I bought X?" experiments. |
| `comparison_service.py` | Compares several stocks side by side. |
| `learning_service.py` | The lessons and quiz grading. |
| `stock_service.py` | Looks up and searches stocks. |
| `watchlist_service.py` / `journal_service.py` | Tracked stocks / a running log. |
| `risk_profile_service.py` | The risk questionnaire and scoring. |

### `cli.py` (project root)
The whole app in a terminal window. It imports the same services above and shows
them as friendly menus. Great for understanding the project without any web
concepts.

### `src/` (the website)
React code. The most useful files:
`src/App.jsx` (decides which page to show), `src/api.js` (talks to the brain),
and the pages in `src/components/`.

---

## 5. How to run it

You need **Python** and **Node.js** installed once. Then, in this folder:

### A) Use the website
```bash
python run.py        # terminal 1: starts the Python brain
npm install          # first time only
npm run dev          # terminal 2: starts the website
```
Then open http://localhost:5174/ . API docs: http://127.0.0.1:8010/docs .

### B) Use the terminal app (no browser)
```bash
python cli.py
```
Type the menu numbers to move around. Add `--no-color` for plain text.

### C) Run the automatic tests
```bash
python -m pytest -q
```
Green output means everything works.

> Tip: in VS Code, press `Ctrl+Shift+B` to run the "dev" task, or use the
> "cli" / "tests" tasks from the Run menu. The setup is already in `.vscode/`.

---

## 6. How one click travels through the project

When you click something on the website, this is the journey:

```
You click "Add holding" on the website
        |
        v
src/ (website) sends a request to a web address, e.g. POST /api/portfolio
        |
        v
backend/routes/portfolio_routes.py receives it and checks the input
        |
        v
backend/services/portfolio_service.py does the real work (the maths)
        |
        v
backend/database.py saves the result into backend/data/stocksage.db
        |
        v
The answer travels back as JSON, and src/ draws it on the screen
```

The terminal app (`cli.py`) skips the web part and calls the **services**
directly — same brain, different door.

---

## 7. Words you will see (mini glossary)

| Word | Simple meaning |
| --- | --- |
| **Backend** | The Python brain that does the work. |
| **Frontend** | The website the user sees. |
| **API** | The set of web addresses the frontend is allowed to call. |
| **Route / endpoint** | One web address, e.g. `/api/stocks`. |
| **Service** | A Python file that does one job (the logic). |
| **Database** | Where data is stored. Here it is the file `stocksage.db`. |
| **JSON** | A simple text format for sending data back and forth. |
| **CSV** | A spreadsheet saved as plain text (the `dataset/` files). |
| **SQLite** | A database that is just a single file — no server needed. |
| **Portfolio** | The collection of stocks you own. |
| **Holding** | One stock you own, with a quantity and a buy price. |
| **Volatility** | How much a price bounces around — a measure of risk. |
| **HHI** | A number for how concentrated (un-diversified) you are. |

---

## 8. "I want to change something — where do I look?"

| I want to... | Open this |
| --- | --- |
| Change how risk is calculated | `backend/services/risk_service.py` |
| Change how recommendations are ranked | `backend/services/recommendation_service.py` |
| Change the health score rules | `backend/services/insights_service.py` |
| Add or change a web address | `backend/routes/` |
| Change what data is saved | `backend/database.py` |
| Change a colour or layout | `src/styles.css` |
| Change a page on the website | `src/components/` |
| Change the terminal menus | `cli.py` |

---

## 9. One naming thing (so you are not confused)

The product is shown as **InvestIQ** on screen. Inside the code and the database
you will sometimes see the older name **StockSage** (for example the database
file `stocksage.db` and the cookie `stocksage_session`). They are the same
project — only the displayed brand was renamed.

---

That's the whole tour. When in doubt: start the brain with `python run.py`, and
read the matching file in `backend/services/` to see how a number is calcul