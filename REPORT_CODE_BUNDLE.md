# InvestIQ — Full Source Code Bundle

Generated from the project source. Feed this together with REPORT_PROMPT.md to the report-generating AI. [TO BE FILLED] values are placeholders.

## File index

- `.vscode\extensions.json`
- `.vscode\launch.json`
- `.vscode\settings.json`
- `.vscode\tasks.json`
- `backend\__init__.py`
- `backend\algorithms\__init__.py`
- `backend\algorithms\random_forest.py`
- `backend\app.py`
- `backend\auth.py`
- `backend\config.py`
- `backend\database.py`
- `backend\nlp\__init__.py`
- `backend\nlp\keywords.py`
- `backend\nlp\news.py`
- `backend\nlp\query.py`
- `backend\nlp\sentiment.py`
- `backend\nlp\tokenizer.py`
- `backend\routes\__init__.py`
- `backend\routes\auth_routes.py`
- `backend\routes\insights_routes.py`
- `backend\routes\journal_routes.py`
- `backend\routes\learning_routes.py`
- `backend\routes\model_routes.py`
- `backend\routes\nlp_routes.py`
- `backend\routes\portfolio_routes.py`
- `backend\routes\recommendation_routes.py`
- `backend\routes\risk_routes.py`
- `backend\routes\stock_routes.py`
- `backend\routes\watchlist_routes.py`
- `backend\schemas.py`
- `backend\services\__init__.py`
- `backend\services\comparison_service.py`
- `backend\services\insights_service.py`
- `backend\services\journal_service.py`
- `backend\services\learning_service.py`
- `backend\services\market_math.py`
- `backend\services\model_training_service.py`
- `backend\services\novelty_service.py`
- `backend\services\portfolio_service.py`
- `backend\services\random_forest_service.py`
- `backend\services\recommendation_service.py`
- `backend\services\risk_profile_service.py`
- `backend\services\risk_service.py`
- `backend\services\simulator_service.py`
- `backend\services\stock_service.py`
- `backend\services\tokenization.py`
- `backend\services\watchlist_service.py`
- `backend\utils\__init__.py`
- `backend\utils\importer.py`
- `cli.py`
- `index.html`
- `package.json`
- `run.py`
- `src\api.js`
- `src\App.jsx`
- `src\beginner.jsx`
- `src\components\Dashboard.jsx`
- `src\components\ExperiencePage.jsx`
- `src\components\FallingStocks.jsx`
- `src\components\LoginPage.jsx`
- `src\components\SiteNav.jsx`
- `src\components\TickerStrip.jsx`
- `src\components\workspace\Account.jsx`
- `src\components\workspace\Insights.jsx`
- `src\components\workspace\Learning.jsx`
- `src\components\workspace\Market.jsx`
- `src\components\workspace\Overview.jsx`
- `src\components\workspace\parts.jsx`
- `src\components\workspace\Portfolio.jsx`
- `src\components\workspace\Watchlist.jsx`
- `src\components\workspace\WorkspaceNav.jsx`
- `src\config.js`
- `src\glossary.js`
- `src\main.jsx`
- `src\styles.css`
- `src\utils.js`
- `src\workspace.js`
- `tests\conftest.py`
- `tests\test_auth.py`
- `tests\test_explain_compare.py`
- `tests\test_importer.py`
- `tests\test_insights.py`
- `tests\test_learning.py`
- `tests\test_nlp.py`
- `tests\test_novelty.py`
- `tests\test_portfolio.py`
- `tests\test_random_forest.py`
- `tests\test_recommendations.py`
- `tests\test_risk.py`
- `tests\test_stocks.py`
- `tests\test_tokenization.py`
- `tests\test_watchlist_journal.py`
- `train_random_forest.py`
- `vite.config.js`

---

## `.vscode\extensions.json`

```json
{
  "recommendations": [
    "ms-python.python",
    "ms-python.vscode-pylance",
    "ms-python.debugpy",
    "dbaeumer.vscode-eslint",
    "esbenp.prettier-vscode"
  ]
}
```

---

## `.vscode\launch.json`

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Backend (uvicorn)",
      "type": "debugpy",
      "request": "launch",
      "program": "${workspaceFolder}\\run.py",
      "args": ["--no-reload"],
      "cwd": "${workspaceFolder}",
      "python": "${workspaceFolder}\\.venv\\Scripts\\python.exe",
      "console": "integratedTerminal",
      "justMyCode": true
    },
    {
      "name": "Open app in Chrome",
      "type": "pwa-chrome",
      "request": "launch",
      "url": "http://127.0.0.1:5174/",
      "webRoot": "${workspaceFolder}/src"
    }
  ],
  "compounds": [
    {
      "name": "Full stack",
      "configurations": ["Backend (uvicorn)", "Open app in Chrome"],
      "stopAll": true
    }
  ]
}
```

---

## `.vscode\settings.json`

```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}\\.venv\\Scripts\\python.exe",
  "python.terminal.activateEnvironment": true,
  "python.analysis.extraPaths": ["${workspaceFolder}"],
  "python.testing.pytestEnabled": true,
  "python.testing.unittestEnabled": false,
  "python.testing.pytestArgs": ["."],
  "editor.formatOnSave": false,
  "files.exclude": {
    "**/__pycache__": true,
    "**/*.pyc": true,
    "**/dist": true
  },
  "search.exclude": {
    "**/dist": true,
    "**/.venv": true,
    "**/node_modules": true,
    "**/backend/data": true
  },
  "terminal.integrated.cwd": "${workspaceFolder}"
}
```

---

## `.vscode\tasks.json`

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "backend",
      "type": "shell",
      "command": "${workspaceFolder}\\.venv\\Scripts\\python.exe",
      "args": ["run.py", "--no-reload"],
      "options": {
        "cwd": "${workspaceFolder}"
      },
      "isBackground": true,
      "problemMatcher": {
        "owner": "python",
        "pattern": { "regexp": "^$" },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Started server process",
          "endsPattern": "Application startup complete"
        }
      },
      "presentation": {
        "group": "dev",
        "panel": "dedicated",
        "reveal": "always"
      }
    },
    {
      "label": "frontend",
      "type": "shell",
      "command": "npm run dev",
      "options": {
        "cwd": "${workspaceFolder}"
      },
      "isBackground": true,
      "problemMatcher": {
        "owner": "vite",
        "pattern": { "regexp": "^$" },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "VITE v",
          "endsPattern": "ready in"
        }
      },
      "presentation": {
        "group": "dev",
        "panel": "dedicated",
        "reveal": "always"
      }
    },
    {
      "label": "cli",
      "type": "shell",
      "command": "${workspaceFolder}\\.venv\\Scripts\\python.exe",
      "args": ["cli.py"],
      "options": {
        "cwd": "${workspaceFolder}"
      },
      "presentation": {
        "panel": "dedicated",
        "reveal": "always"
      },
      "problemMatcher": []
    },
    {
      "label": "tests",
      "type": "shell",
      "command": "${workspaceFolder}\\.venv\\Scripts\\python.exe",
      "args": ["-m", "pytest", "-q"],
      "options": {
        "cwd": "${workspaceFolder}"
      },
      "problemMatcher": []
    },
    {
      "label": "build",
      "type": "shell",
      "command": "npm run build",
      "options": {
        "cwd": "${workspaceFolder}"
      },
      "problemMatcher": []
    },
    {
      "label": "dev",
      "type": "process",
      "command": "cmd.exe",
      "args": ["/c", "${workspaceFolder}\\START_APP.bat"],
      "group": { "kind": "build", "isDefault": true },
      "problemMatcher": [],
      "presentation": {
        "reveal": "always",
        "panel": "dedicated"
      }
    }
  ]
}
```

---

## `backend\__init__.py`

```python

```

---

## `backend\algorithms\__init__.py`

```python

```

---

## `backend\algorithms\random_forest.py`

```python
from __future__ import annotations

import numpy as np


def _variance_reduction_split(column: np.ndarray, y: np.ndarray):
    order = np.argsort(column)
    sorted_col = column[order]
    sorted_y = y[order]

    distinct = np.flatnonzero(sorted_col[1:] != sorted_col[:-1])
    if distinct.size == 0:
        return None
    n = len(y)
    cumsum = np.cumsum(sorted_y)
    cumsum_sq = np.cumsum(sorted_y ** 2)
    total = float(cumsum[-1])
    total_sq = float(cumsum_sq[-1])
    parent_variation = total_sq - total ** 2 / n

    best_gain = 1e-12
    best_threshold = None

    for i in distinct:
        left_n = int(i) + 1
        right_n = n - left_n
        left_sum = float(cumsum[i])
        right_sum = total - left_sum
        left_sum_sq = float(cumsum_sq[i])
        right_sum_sq = total_sq - left_sum_sq

        left_variation = left_sum_sq - left_sum ** 2 / left_n
        right_variation = right_sum_sq - right_sum ** 2 / right_n
        gain = parent_variation - (left_variation + right_variation)

        if gain > best_gain:
            best_gain = gain
            best_threshold = (float(sorted_col[i]) + float(sorted_col[i + 1])) / 2.0

    if best_threshold is None:
        return None
    return best_gain, best_threshold


def _build_tree(
    X: np.ndarray,
    y: np.ndarray,
    depth: int,
    max_depth: int | None,
    min_samples_split: int,
    max_features: int,
    rng: np.random.Generator,
) -> dict:
    node = {"value": float(np.mean(y))}

    if len(y) < min_samples_split:
        return node
    if max_depth is not None and depth >= max_depth:
        return node
    if np.all(y == y[0]):
        return node

    n_features = X.shape[1]
    k = max(1, min(max_features, n_features))
    features = rng.choice(n_features, size=k, replace=False)

    best_gain = 1e-12
    best_feature = None
    best_threshold = None

    for feature in features:
        result = _variance_reduction_split(X[:, feature], y)
        if result is None:
            continue
        gain, threshold = result
        if gain > best_gain:
            best_gain = gain
            best_feature = int(feature)
            best_threshold = threshold

    if best_feature is None:
        return node

    mask = X[:, best_feature] <= best_threshold
    node["feature"] = best_feature
    node["threshold"] = best_threshold
    node["left"] = _build_tree(
        X[mask], y[mask], depth + 1, max_depth, min_samples_split, max_features, rng
    )
    node["right"] = _build_tree(
        X[~mask], y[~mask], depth + 1, max_depth, min_samples_split, max_features, rng
    )
    return node


def _tree_predict(node: dict, row: np.ndarray) -> float:
    while "feature" in node:
        if row[node["feature"]] <= node["threshold"]:
            node = node["left"]
        else:
            node = node["right"]
    return node["value"]


def _resolve_max_features(max_features, n_features: int) -> int:
    if max_features is None:
        return n_features
    if isinstance(max_features, str):
        if max_features == "sqrt":
            return max(1, int(np.sqrt(n_features)))
        if max_features == "log2":
            return max(1, int(np.log2(n_features)))
        raise ValueError(f"unknown max_features: {max_features!r}")
    if isinstance(max_features, float):
        return max(1, int(max_features * n_features))
    return max(1, int(max_features))


class RandomForestRegressor:
    def __init__(
        self,
        n_estimators: int = 100,
        max_depth: int | None = None,
        min_samples_split: int = 2,
        max_features="sqrt",
        bootstrap: bool = True,
        random_state: int | None = None,
    ):
        self.n_estimators = n_estimators
        self.max_depth = max_depth
        self.min_samples_split = min_samples_split
        self.max_features = max_features
        self.bootstrap = bootstrap
        self.random_state = random_state
        self.trees_: list[dict] = []

    def fit(self, X, y) -> "RandomForestRegressor":
        X = np.asarray(X, dtype=float)
        y = np.asarray(y, dtype=float).ravel()

        if X.ndim != 2:
            raise ValueError("X must be a 2D array")
        if len(X) != len(y):
            raise ValueError("X and y have different lengths")
        if len(y) == 0:
            raise ValueError("cannot fit on empty data")

        rng = np.random.default_rng(self.random_state)
        n_samples = len(y)
        n_features = X.shape[1]
        k = _resolve_max_features(self.max_features, n_features)

        self.trees_ = []
        for _ in range(self.n_estimators):
            if self.bootstrap:
                indices = rng.integers(0, n_samples, size=n_samples)
            else:
                indices = np.arange(n_samples)
            tree = _build_tree(
                X[indices],
                y[indices],
                depth=0,
                max_depth=self.max_depth,
                min_samples_split=self.min_samples_split,
                max_features=k,
                rng=rng,
            )
            self.trees_.append(tree)

        return self

    def predict(self, X) -> np.ndarray:
        if not self.trees_:
            raise ValueError("model is not fitted")
        X = np.asarray(X, dtype=float)
        if X.ndim == 1:
            X = X.reshape(1, -1)
        predictions = np.array(
            [[_tree_predict(tree, row) for tree in self.trees_] for row in X]
        )
        return predictions.mean(axis=1)
```

---

## `backend\app.py`

```python
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from . import config, database
from .routes import (
    auth_routes,
    insights_routes,
    journal_routes,
    learning_routes,
    model_routes,
    nlp_routes,
    portfolio_routes,
    recommendation_routes,
    risk_routes,
    stock_routes,
    watchlist_routes,
)
from .services import stock_service


@asynccontextmanager
async def lifespan(app: FastAPI):
    database.init_db()
    stock_service.refresh()
    yield


app = FastAPI(
    title="StockSage API",
    version="0.1.0",
    description="Live Stock Portfolio Recommendation System backend",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=config.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_routes.router)
app.include_router(stock_routes.router)
app.include_router(portfolio_routes.router)
app.include_router(risk_routes.router)
app.include_router(recommendation_routes.router)
app.include_router(learning_routes.router)
app.include_router(model_routes.router)
app.include_router(nlp_routes.router)
app.include_router(insights_routes.router)
app.include_router(watchlist_routes.router)
app.include_router(journal_routes.router)


@app.get("/api/health", tags=["system"])
def health():
    return {"status": "ok", "service": "InvestIQ", "version": "0.1.0"}
```

---

## `backend\auth.py`

```python
import secrets
import time
from datetime import datetime, timezone
from typing import Annotated

import bcrypt
from fastapi import Cookie, HTTPException, Response

from . import config, database


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def verify_password(password: str, password_hash: str) -> bool:
    try:
        return bcrypt.checkpw(password.encode("utf-8"), password_hash.encode("utf-8"))
    except ValueError:
        return False


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def create_session(connection, user_id: int) -> str:
    token = secrets.token_urlsafe(32)
    connection.execute(
        "INSERT INTO sessions (token, user_id, created_at, expires_at)"
        " VALUES (?, ?, ?, ?)",
        (
            token,
            user_id,
            utc_now_iso(),
            int(time.time()) + config.SESSION_DAYS * 86400,
        ),
    )
    return token


def set_session_cookie(response: Response, token: str) -> None:
    response.set_cookie(
        key=config.SESSION_COOKIE,
        value=token,
        max_age=config.SESSION_DAYS * 86400,
        httponly=True,
        samesite="lax",
        path="/",
    )


def clear_session_cookie(response: Response) -> None:
    response.delete_cookie(key=config.SESSION_COOKIE, path="/")


def public_user(row) -> dict:
    return {
        "id": row["id"],
        "name": row["name"],
        "email": row["email"],
        "family_income": row["family_income"],
        "account_balance": row["account_balance"],
        "used_platform": bool(row["used_platform"]),
        "experience_level": row["experience_level"],
        "risk_profile": row["risk_profile"],
    }


def get_current_user(
    session_token: Annotated[
        str | None, Cookie(alias=config.SESSION_COOKIE)
    ] = None,
) -> dict:
    if not session_token:
        raise HTTPException(status_code=401, detail="Not authenticated")

    with database.get_conn() as connection:
        row = connection.execute(
            "SELECT u.* FROM sessions s"
            " JOIN users u ON u.id = s.user_id"
            " WHERE s.token = ? AND s.expires_at > ?",
            (session_token, int(time.time())),
        ).fetchone()

    if row is None:
        raise HTTPException(status_code=401, detail="Session expired or invalid")

    return dict(row)
```

---

## `backend\config.py`

```python
from pathlib import Path
import os

BACKEND_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BACKEND_DIR.parent
DATASET_DIR = PROJECT_DIR / "dataset"
DEFAULT_DB_PATH = BACKEND_DIR / "data" / "stocksage.db"
DB_PATH = Path(os.environ.get("STOCKSAGE_DB", DEFAULT_DB_PATH))

SESSION_COOKIE = "stocksage_session"
SESSION_DAYS = 7

ALLOWED_ORIGINS = [
    "http://localhost:5174",
    "http://127.0.0.1:5174",
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]
```

---

## `backend\database.py`

```python
import sqlite3
from contextlib import contextmanager

from . import config

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE COLLATE NOCASE,
    password_hash TEXT NOT NULL,
    family_income REAL NOT NULL DEFAULT 0 CHECK (family_income >= 0),
    account_balance REAL NOT NULL DEFAULT 0 CHECK (account_balance >= 0),
    used_platform INTEGER NOT NULL DEFAULT 0,
    experience_level TEXT,
    risk_profile TEXT,
    created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS sessions (
    token TEXT PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    created_at TEXT NOT NULL,
    expires_at INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS stocks (
    symbol TEXT PRIMARY KEY,
    company_name TEXT NOT NULL,
    sector TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS price_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    symbol TEXT NOT NULL REFERENCES stocks(symbol) ON DELETE CASCADE,
    date TEXT NOT NULL,
    open REAL NOT NULL,
    high REAL NOT NULL,
    low REAL NOT NULL,
    close REAL NOT NULL,
    volume REAL NOT NULL,
    UNIQUE (symbol, date)
);

CREATE INDEX IF NOT EXISTS idx_prices_symbol_date
    ON price_history (symbol, date);

CREATE TABLE IF NOT EXISTS holdings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    symbol TEXT NOT NULL REFERENCES stocks(symbol),
    quantity REAL NOT NULL CHECK (quantity > 0),
    purchase_price REAL NOT NULL CHECK (purchase_price > 0),
    purchase_date TEXT NOT NULL,
    created_at TEXT NOT NULL,
    UNIQUE (user_id, symbol)
);

CREATE TABLE IF NOT EXISTS learning_progress (
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    topic_id TEXT NOT NULL,
    quiz_score REAL,
    completed_at TEXT,
    PRIMARY KEY (user_id, topic_id)
);

CREATE TABLE IF NOT EXISTS recommendations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    symbol TEXT NOT NULL,
    score REAL NOT NULL,
    rationale TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS risk_alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    alert_type TEXT NOT NULL,
    severity TEXT NOT NULL,
    message TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS watchlist (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    symbol TEXT NOT NULL REFERENCES stocks(symbol) ON DELETE CASCADE,
    first_price REAL,
    first_price_date TEXT,
    added_at TEXT NOT NULL,
    UNIQUE (user_id, symbol)
);

CREATE TABLE IF NOT EXISTS journal (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    action TEXT NOT NULL,
    symbol TEXT NOT NULL,
    quantity REAL,
    price REAL,
    note TEXT,
    created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_journal_user
    ON journal (user_id, id);
"""


def connect() -> sqlite3.Connection:
    config.DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(config.DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


@contextmanager
def get_conn():
    connection = connect()
    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def init_db() -> None:
    with get_conn() as connection:
        connection.executescript(SCHEMA)
        columns = {
            row["name"]
            for row in connection.execute("PRAGMA table_info(users)").fetchall()
        }
        if "risk_profile" not in columns:
            connection.execute("ALTER TABLE users ADD COLUMN risk_profile TEXT")
```

---

## `backend\nlp\__init__.py`

```python
from .tokenizer import (
    STOPWORDS,
    normalize,
    preprocess,
    subword_tokenize,
    tokenize,
    word_tokens,
)
from .keywords import extract_keywords, term_frequencies, tfidf
from .sentiment import BEARISH_LEXICON, BULLISH_LEXICON, combine_sentiments, sentiment
from .news import MOCK_HEADLINES, headlines_for, news_for
from .query import answer_query, extract_entities, extract_intent

__all__ = [
    "STOPWORDS",
    "normalize",
    "preprocess",
    "subword_tokenize",
    "tokenize",
    "word_tokens",
    "extract_keywords",
    "term_frequencies",
    "tfidf",
    "BEARISH_LEXICON",
    "BULLISH_LEXICON",
    "sentiment",
    "combine_sentiments",
    "MOCK_HEADLINES",
    "headlines_for",
    "news_for",
    "answer_query",
    "extract_entities",
    "extract_intent",
]
```

---

## `backend\nlp\keywords.py`

```python
import math
from collections import Counter

from .tokenizer import tokenize


def term_frequencies(text: str | None, remove_stopwords: bool = True) -> dict[str, int]:
    return dict(Counter(tokenize(text, remove_stopwords=remove_stopwords)))


def extract_keywords(
    texts: str | list[str] | None,
    top_k: int = 10,
    remove_stopwords: bool = True,
) -> list[dict]:
    if texts is None:
        documents: list[str] = []
    elif isinstance(texts, str):
        documents = [texts]
    else:
        documents = [doc for doc in texts if doc]

    counts: Counter = Counter()
    for document in documents:
        counts.update(tokenize(document, remove_stopwords=remove_stopwords))

    total = sum(counts.values()) or 1
    keywords = [
        {"keyword": term, "count": count, "frequency": round(count / total, 6)}
        for term, count in counts.most_common(top_k)
    ]
    return keywords


def tfidf(documents: list[str], top_k: int = 10) -> list[dict]:
    tokenized = [tokenize(doc, remove_stopwords=True) for doc in documents if doc]
    n_docs = len(tokenized) or 1

    document_frequency: Counter = Counter()
    for tokens in tokenized:
        document_frequency.update(set(tokens))

    scores: Counter = Counter()
    for tokens in tokenized:
        counts = Counter(tokens)
        total = sum(counts.values()) or 1
        for term, count in counts.items():
            tf = count / total
            idf = math.log((1 + n_docs) / (1 + document_frequency[term])) + 1.0
            scores[term] += tf * idf

    return [
        {"keyword": term, "score": round(score, 6)}
        for term, score in scores.most_common(top_k)
    ]
```

---

## `backend\nlp\news.py`

```python
from .keywords import extract_keywords
from .sentiment import combine_sentiments, sentiment

MOCK_HEADLINES: dict[str, list[str]] = {
    "BA": [
        "Boeing beats delivery estimates as 737 production ramps up",
        "Boeing wins record order for 787 Dreamliner fleet",
        "Boeing faces new safety review after inspection findings",
        "Boeing revenue rises as commercial recovery continues",
    ],
    "MCD": [
        "McDonald's reports strong same-store sales growth",
        "McDonald's global expansion boosts revenue and profit",
        "McDonald's franchise renewals and royalty income rally",
        "McDonald's faces supply cost pressure but margins hold",
    ],
    "CAT": [
        "Caterpillar beats earnings on strong construction demand",
        "Caterpillar orders surge amid infrastructure spending boom",
        "Caterpillar revenue rises as mining recovery accelerates",
        "Caterpillar warns of slowing demand in some regions",
    ],
    "HD": [
        "Home Depot reports record sales on housing strength",
        "Home Depot gains as home improvement demand rises",
        "Home Depot margins improve with lower supply costs",
        "Home Depot upgraded to outperform by analysts",
    ],
    "AABA": [
        "Altaba announces continued share buyback after tax receivable",
        "Altaba weighs liquidation as investments outweigh operations",
        "Altaba revenue declines as legacy business shrinks",
        "Altaba governance review raises uncertainty for shareholders",
    ],
    "AAPL": [
        "Apple beats revenue estimates on strong iPhone sales",
        "Apple launches new products as services growth accelerates",
        "Apple shares rise on record revenue and buyback",
        "Apple faces antitrust scrutiny in several markets",
    ],
    "MSFT": [
        "Microsoft cloud revenue surges to record highs",
        "Microsoft upgraded to outperform on Azure growth",
        "Microsoft profit rises as enterprise demand expands",
        "Microsoft shares rally on strong guidance",
    ],
    "AMZN": [
        "Amazon revenue grows as cloud and retail strengthen",
        "Amazon beats profit estimates on advertising gains",
        "Amazon expands logistics network to boost delivery",
        "Amazon faces scrutiny over competition concerns",
    ],
}

GENERIC_HEADLINES = [
    "{company} reports quarterly results in line with expectations",
    "{company} shares stable as investors weigh market conditions",
    "{company} maintains outlook amid mixed industry trends",
]


def headlines_for(symbol: str, company_name: str | None = None) -> list[str]:
    key = (symbol or "").strip().upper()
    if key in MOCK_HEADLINES:
        return list(MOCK_HEADLINES[key])
    company = company_name or key or "The company"
    return [template.format(company=company) for template in GENERIC_HEADLINES]


def news_for(symbol: str, company_name: str | None = None, top_k: int = 8) -> dict:
    key = (symbol or "").strip().upper()
    headlines = headlines_for(key, company_name)

    per_headline = [sentiment(headline) for headline in headlines]
    overall = combine_sentiments(per_headline)

    return {
        "symbol": key,
        "headlines": [
            {
                "text": headline,
                "sentiment": verdict["label"],
                "score": verdict["score"],
                "tokens": verdict["tokens"],
            }
            for headline, verdict in zip(headlines, per_headline)
        ],
        "keywords": extract_keywords(headlines, top_k=top_k),
        "sentiment": overall,
        "is_mock": True,
        "note": "Sample/mock financial headlines for demonstration; not live news.",
    }
```

---

## `backend\nlp\query.py`

```python
from ..services import recommendation_service
from .tokenizer import tokenize, word_tokens

RISK_PROFILES = {"conservative": 25.0, "moderate": 40.0, "aggressive": None}
PROFILE_ALIASES = {
    "conservative": "conservative",
    "beginner": "conservative",
    "safe": "conservative",
    "cautious": "conservative",
    "moderate": "moderate",
    "intermediate": "moderate",
    "balanced": "moderate",
    "aggressive": "aggressive",
    "advanced": "aggressive",
    "growth": "aggressive",
}

METRIC_SYNONYMS = {
    "volatility": ["volatility", "vol", "risk", "stable", "stability", "swing", "swings"],
    "return": ["return", "returns", "growth", "gain", "gains", "performance", "performing", "profit"],
    "ratio": ["ratio", "sharpe", "efficiency", "return-to-risk", "return-per-risk"],
    "score": ["score", "scored", "ranking", "rank", "top", "best", "recommendation", "recommended"],
    "penalty": ["penalty", "penalized", "penalised", "penalise", "penalize", "concentration", "overweight", "sector"],
    "sector": ["sector", "industry", "segment"],
    "cap": ["cap", "capped", "threshold", "limit"],
}

LOWEST_WORDS = {"lowest", "least", "smallest", "minimum", "min", "least-risk", "safest", "calmest", "quietest"}
HIGHEST_WORDS = {"highest", "most", "largest", "maximum", "max", "top", "best", "greatest", "strongest"}
WHY_WORDS = {"why", "explain", "because", "reason", "reasons"}
WHICH_WORDS = {"which", "what", "who", "where", "name"}

METRIC_FIELDS = {
    "volatility": ("volatility_percent", "lowest", "annualized volatility"),
    "return": ("annualized_return_percent", "highest", "annualized return"),
    "ratio": ("risk_adjusted_ratio", "highest", "risk-adjusted ratio"),
    "score": ("score", "highest", "score"),
}


def extract_entities(question: str, known_symbols=None, known_sectors=None) -> dict:
    raw_tokens = word_tokens(question, remove_stopwords=False)
    tokens = tokenize(question, remove_stopwords=True)
    token_set = set(raw_tokens) | set(tokens)

    symbols = []
    if known_symbols:
        known = {symbol.upper(): symbol.upper() for symbol in known_symbols}
        for token in raw_tokens:
            upper = token.upper()
            if upper in known and known[upper] not in symbols:
                symbols.append(known[upper])

    profile = None
    for token in token_set:
        lowered = token.lower()
        if lowered in PROFILE_ALIASES:
            profile = PROFILE_ALIASES[lowered]
            break

    metrics = []
    for metric, synonyms in METRIC_SYNONYMS.items():
        if any(synonym in token_set for synonym in synonyms):
            metrics.append(metric)

    sector = None
    if known_sectors:
        lowered_question = question.lower()
        for candidate in known_sectors:
            if candidate.lower() in lowered_question:
                sector = candidate
                break

    return {
        "tickers": symbols,
        "profile": profile,
        "metrics": metrics,
        "sector": sector,
        "raw_tokens": raw_tokens,
        "tokens": tokens,
    }


def extract_intent(question: str, entities: dict) -> dict:
    token_set = set(entities.get("raw_tokens", [])) | set(entities.get("tokens", []))

    direction = None
    if token_set & LOWEST_WORDS:
        direction = "lowest"
    elif token_set & HIGHEST_WORDS:
        direction = "highest"

    if token_set & WHY_WORDS:
        kind = "explain"
    elif "penalty" in entities.get("metrics", []):
        kind = "penalty"
    elif entities.get("tickers"):
        kind = "ticker_metric" if entities.get("metrics") else "ticker_info"
    elif "sector" in entities.get("metrics", []):
        kind = "sector"
    else:
        kind = "superlative"

    metric = None
    for candidate in ("volatility", "return", "ratio", "score", "penalty"):
        if candidate in entities.get("metrics", []):
            metric = candidate
            break
    if metric is None and kind == "superlative":
        metric = "score"

    return {"kind": kind, "metric": metric, "direction": direction}


def _fmt_percent(value: float) -> str:
    return f"{value:.1f}%"


def _sorted(items, field, direction):
    reverse = direction != "lowest"
    return sorted(items, key=lambda item: item.get(field, 0.0), reverse=reverse)


def answer_query(connection, user: dict, question: str) -> dict:
    stocks = connection.execute(
        "SELECT symbol, company_name, sector FROM stocks ORDER BY symbol"
    ).fetchall()
    known_symbols = [row["symbol"] for row in stocks]
    known_sectors = sorted({row["sector"] for row in stocks})
    sector_by_symbol = {row["symbol"]: row["sector"] for row in stocks}
    name_by_symbol = {row["symbol"]: row["company_name"] for row in stocks}

    entities = extract_entities(question, known_symbols, known_sectors)
    intent = extract_intent(question, entities)

    evaluation = recommendation_service._evaluate(connection, user)
    metrics = evaluation["metrics"]
    profile = evaluation["profile"]
    cap = evaluation["volatility_cap"]

    pool = metrics
    profile_used = profile
    if entities["profile"]:
        profile_used = entities["profile"]
        profile_cap = RISK_PROFILES[profile_used]
        pool = [
            item
            for item in metrics
            if profile_cap is None or item["volatility_percent"] <= profile_cap
        ]

    if entities["sector"]:
        pool = [item for item in pool if item["sector"] == entities["sector"]]

    ticker = entities["tickers"][0] if entities["tickers"] else None

    base = {
        "query": question,
        "tokens": entities["tokens"],
        "raw_tokens": entities["raw_tokens"],
        "entities": {
            "tickers": entities["tickers"],
            "profile": entities["profile"],
            "metrics": entities["metrics"],
            "sector": entities["sector"],
        },
        "intent": intent,
        "profile_used": profile_used,
        "volatility_cap": RISK_PROFILES.get(profile_used, cap),
        "existing_volatility_cap": cap,
        "existing_profile": profile,
    }

    if intent["kind"] == "explain" or intent["kind"] == "penalty":
        symbol = ticker
        if symbol is None and intent["kind"] == "penalty":
            penalised = [item for item in metrics if item["penalty_applied"]]
            symbol = penalised[0]["symbol"] if penalised else None

        if symbol is None:
            return {**base, "answer": _fallback_answer(metrics, profile, cap), "data": None}

        explanation = recommendation_service.explain(connection, user, symbol)
        target = next((item for item in metrics if item["symbol"] == symbol), None)

        if explanation is None:
            return {**base, "answer": f"I don't have {symbol} in the dataset.", "data": None}

        penalty_applied = explanation["penalty_applied"]
        sector = explanation["sector"]
        sector_weight = explanation["sector_weight_percent"]
        ratio = explanation["risk_adjusted_ratio"]
        score = explanation["score"]

        if penalty_applied:
            answer = (
                f"{symbol} has a penalty because {sector} is already "
                f"{_fmt_percent(sector_weight)} of your portfolio, at or above the 50% "
                f"sector-concentration threshold. Its risk-adjusted ratio of {ratio:.2f} "
                f"is multiplied by 0.75, reducing the score to {score:.3f}. "
                f"This penalty logic does not change any underlying return, volatility, "
                f"or ratio math."
            )
        else:
            answer = (
                f"{symbol} does not currently have a penalty. A penalty applies only when "
                f"its sector ({sector}) reaches 50% or more of your portfolio; right now "
                f"{sector} is {_fmt_percent(sector_weight)}. "
            )
            eligible_note = (
                "It is excluded by the volatility cap, not penalized."
                if not explanation["eligible"]
                else f"Its score is {score:.3f}."
            )
            answer += eligible_note

        return {**base, "answer": answer, "data": explanation}

    if intent["kind"] in ("ticker_metric", "ticker_info") and ticker:
        target = next((item for item in metrics if item["symbol"] == ticker), None)
        if target is None:
            return {**base, "answer": f"I don't have data for {ticker}.", "data": None}

        metric = intent["metric"]
        name = name_by_symbol.get(ticker, ticker)
        if metric == "volatility":
            answer = f"{ticker} ({name}) annualized volatility is {_fmt_percent(target['volatility_percent'])}."
        elif metric == "return":
            answer = f"{ticker} ({name}) 2017 annualized return is {_fmt_percent(target['annualized_return_percent'])}."
        elif metric == "ratio":
            answer = f"{ticker} ({name}) risk-adjusted ratio is {target['risk_adjusted_ratio']:.2f}."
        elif metric == "score":
            answer = f"{ticker} ({name}) score is {target['score']:.3f}."
        else:
            answer = (
                f"{ticker} ({name}) â€” {target['sector']}. "
                f"2017 return {_fmt_percent(target['annualized_return_percent'])}, "
                f"volatility {_fmt_percent(target['volatility_percent'])}, "
                f"ratio {target['risk_adjusted_ratio']:.2f}, score {target['score']:.3f}."
            )
        return {**base, "answer": answer, "data": target}

    if intent["kind"] == "sector":
        sector = entities["sector"] or (target_sector(metrics, ticker) if ticker else None)
        if ticker:
            sector = sector_by_symbol.get(ticker)
            answer = f"{ticker} is in the {sector} sector."
            return {**base, "answer": answer, "data": {"symbol": ticker, "sector": sector}}
        sectors = sorted({item["sector"] for item in metrics})
        answer = "Sectors in the dataset: " + ", ".join(sectors) + "."
        return {**base, "answer": answer, "data": {"sectors": sectors}}

    metric = intent["metric"] or "score"
    field, default_direction, label = METRIC_FIELDS.get(
        metric, ("score", "highest", "score")
    )
    direction = intent["direction"] or default_direction

    ranked = _sorted(pool, field, direction)
    if not ranked:
        return {**base, "answer": _fallback_answer(metrics, profile, cap), "data": None}

    winner = ranked[0]
    direction_word = "lowest" if direction == "lowest" else "highest"
    profile_phrase = f" ({profile_used} profile)" if entities["profile"] else ""

    value = winner[field]
    if field.endswith("_percent"):
        value_text = _fmt_percent(value)
    else:
        value_text = f"{value:.3f}" if field == "score" else f"{value:.2f}"

    answer = (
        f"{winner['symbol']} ({winner['company_name']}) has the {direction_word} "
        f"{label}{profile_phrase}: {value_text}. "
        f"{winner['sector']} Â· 2017 return {_fmt_percent(winner['annualized_return_percent'])} Â· "
        f"volatility {_fmt_percent(winner['volatility_percent'])} Â· score {winner['score']:.3f}."
    )

    return {**base, "answer": answer, "data": winner}


def target_sector(metrics, ticker):
    if not ticker:
        return None
    item = next((entry for entry in metrics if entry["symbol"] == ticker), None)
    return item["sector"] if item else None


def _fallback_answer(metrics, profile, cap) -> str:
    cap_text = "no volatility cap" if cap is None else f"a {cap:.0f}% volatility cap"
    return (
        f"I couldn't match that to a specific stock or metric. Under the {profile} "
        f"profile ({cap_text}), {len(metrics)} stocks are ranked by 2017 return per "
        f"unit of risk. Try asking e.g. \"Which conservative stock has the lowest "
        f"volatility?\" or \"Why does AABA have a penalty?\""
    )
```

---

## `backend\nlp\sentiment.py`

```python
from .tokenizer import tokenize, word_tokens

__all__ = ["BEARISH_LEXICON", "BULLISH_LEXICON", "sentiment", "combine_sentiments"]

BULLISH_LEXICON = frozenset(
    {
        "beat", "beats", "beating", "strong", "strength", "growth", "growing",
        "grew", "gain", "gains", "gained", "profit", "profitable", "profits",
        "rally", "rallies", "rallied", "surge", "surged", "surging", "rise",
        "rises", "rose", "rising", "up", "upgrade", "upgraded", "outperform",
        "outperformed", "bullish", "record", "high", "higher", "boost",
        "boosted", "recovery", "recovered", "rebound", "rebounded", "win",
        "wins", "winning", "success", "successful", "optimistic", "upside",
        "buy", "buying", "exceed", "exceeded", "exceeds", "topped", "top",
        "soar", "soared", "soaring", "jump", "jumped", "jumping", "advance",
        "advanced", "positive", "robust", "resilient", "innovation",
        "innovative", "demand", "expand", "expanded", "expansion", "dividend",
        "dividends", "acquisition", "milestone", "breakthrough", "approval",
        "approved", "launch", "launched", "confident", "confidence", "secure",
        "secured", "accelerate", "accelerated", "accelerating", "momentum",
    }
)

BEARISH_LEXICON = frozenset(
    {
        "miss", "misses", "missed", "weak", "weakness", "weaker", "loss",
        "losses", "lost", "decline", "declined", "declining", "declines",
        "drop", "dropped", "dropping", "fall", "falls", "fell", "falling",
        "down", "downgrade", "downgraded", "underperform", "underperformed",
        "bearish", "low", "lower", "lowest", "cut", "cuts", "cutting",
        "slash", "slashed", "reduce", "reduced", "reduction", "layoff",
        "layoffs", "job cuts", "fired", "shutdown", "shutdowns", "close",
        "closed", "closing", "recall", "recalls", "recalled", "lawsuit",
        "lawsuits", "investigation", "investigated", "fraud", "scandal",
        "warning", "warned", "warns", "concern", "concerns", "risk", "risks",
        "risky", "volatile", "volatility", "uncertainty", "uncertain",
        "pessimistic", "downside", "sell", "selling", "sold", "short",
        "crash", "crashed", "plunge", "plunged", "plunging", "slump",
        "slumped", "tumble", "tumbled", "sink", "sank", "sinking", "negative",
        "deficit", "debt", "bankruptcy", "bankrupt", "default", "penalty",
        "penalized", "fine", "fined", "scrutiny", "slowdown", "slowing",
        "recession", "contraction", "shrink", "shrinking", "disappoint",
        "disappointed", "disappointing", "disappoints", "halt", "halted",
        "suspend", "suspended", "delay", "delayed", "withdraw", "withdrawn",
    }
)

NEGATIONS = frozenset({"not", "no", "never", "nor", "without", "hardly", "barely"})

POSITIVE_WORDS = BULLISH_LEXICON
NEGATIVE_WORDS = BEARISH_LEXICON


def sentiment(text: str | None) -> dict:
    raw_tokens = word_tokens(text, remove_stopwords=False)
    tokens = tokenize(text, remove_stopwords=True)

    bullish = 0
    bearish = 0
    for index, token in enumerate(raw_tokens):
        if token in NEGATIONS:
            continue
        hit_bullish = token in BULLISH_LEXICON
        hit_bearish = token in BEARISH_LEXICON
        if not hit_bullish and not hit_bearish:
            continue
        negated = index > 0 and raw_tokens[index - 1] in NEGATIONS
        if negated:
            hit_bullish, hit_bearish = hit_bearish, hit_bullish
        if hit_bullish:
            bullish += 1
        if hit_bearish:
            bearish += 1

    scored = bullish + bearish
    score = (bullish - bearish) / scored if scored else 0.0
    if score > 0.05:
        label = "bullish"
    elif score < -0.05:
        label = "bearish"
    else:
        label = "neutral"

    return {
        "label": label,
        "score": round(score, 4),
        "bullish_hits": bullish,
        "bearish_hits": bearish,
        "tokens": tokens,
    }


def combine_sentiments(items: list[dict]) -> dict:
    bullish = sum(item["bullish_hits"] for item in items)
    bearish = sum(item["bearish_hits"] for item in items)
    scored = bullish + bearish
    score = (bullish - bearish) / scored if scored else 0.0
    if score > 0.05:
        label = "bullish"
    elif score < -0.05:
        label = "bearish"
    else:
        label = "neutral"
    return {
        "label": label,
        "score": round(score, 4),
        "bullish_hits": bullish,
        "bearish_hits": bearish,
    }
```

---

## `backend\nlp\tokenizer.py`

```python
import re

STOPWORDS = frozenset(
    {
        "a", "about", "above", "after", "again", "against", "all", "am", "an",
        "and", "any", "are", "aren't", "as", "at", "be", "because", "been",
        "before", "being", "below", "between", "both", "but", "by", "can",
        "can't", "cannot", "could", "couldn't", "did", "didn't", "do", "does",
        "doesn't", "doing", "don't", "down", "during", "each", "few", "for",
        "from", "further", "had", "hadn't", "has", "hasn't", "have", "haven't",
        "having", "he", "he'd", "he'll", "he's", "her", "here", "here's",
        "hers", "herself", "him", "himself", "his", "how", "how's", "i",
        "i'd", "i'll", "i'm", "i've", "if", "in", "into", "is", "isn't", "it",
        "it's", "its", "itself", "let's", "me", "more", "most", "mustn't",
        "my", "myself", "no", "nor", "not", "of", "off", "on", "once", "only",
        "or", "other", "ought", "our", "ours", "ourselves", "out", "over",
        "own", "same", "shan't", "she", "she'd", "she'll", "she's", "should",
        "shouldn't", "so", "some", "such", "than", "that", "that's", "the",
        "their", "theirs", "them", "themselves", "then", "there", "there's",
        "these", "they", "they'd", "they'll", "they're", "they've", "this",
        "those", "through", "to", "too", "under", "until", "up", "very", "was",
        "wasn't", "we", "we'd", "we'll", "we're", "we've", "were", "weren't",
        "what", "what's", "when", "when's", "where", "where's", "which",
        "while", "who", "who's", "whom", "why", "why's", "with", "won't",
        "would", "wouldn't", "you", "you'd", "you'll", "you're", "you've",
        "your", "yours", "yourself", "yourselves", "s", "t",
    }
)

PUNCTUATION_PATTERN = re.compile(r"[^\w\s]", re.UNICODE)
WORD_PATTERN = re.compile(r"[a-z0-9]+")
WHITESPACE_PATTERN = re.compile(r"\s+")
CAMEL_PATTERN = re.compile(r"(?<=[a-z0-9])(?=[A-Z])")


def preprocess(text: str | None) -> str:
    if not text:
        return ""
    lowered = str(text).lower()
    no_punctuation = PUNCTUATION_PATTERN.sub(" ", lowered)
    return WHITESPACE_PATTERN.sub(" ", no_punctuation).strip()


def normalize(text: str | None) -> str:
    return preprocess(text)


def word_tokens(text: str | None, remove_stopwords: bool = False) -> list[str]:
    tokens = WORD_PATTERN.findall(preprocess(text))
    if remove_stopwords:
        tokens = [token for token in tokens if token not in STOPWORDS]
    return tokens


def tokenize(text: str | None, remove_stopwords: bool = True) -> list[str]:
    return word_tokens(text, remove_stopwords=remove_stopwords)


def subword_tokenize(
    text: str | None, min_n: int = 3, max_n: int = 5, remove_stopwords: bool = True
) -> list[str]:
    if min_n < 1 or max_n < min_n:
        raise ValueError("require 1 <= min_n <= max_n")

    words = word_tokens(text, remove_stopwords=remove_stopwords)
    subwords: list[str] = []
    for word in words:
        split_word = CAMEL_PATTERN.sub(" ", word)
        pieces = WORD_PATTERN.findall(split_word.lower()) or [word]
        for piece in pieces:
            subwords.append(piece)
            padded = f"<{piece}>"
            for n in range(min_n, max_n + 1):
                if len(padded) < n:
                    continue
                for i in range(len(padded) - n + 1):
                    subwords.append(padded[i : i + n])
    return subwords
```

---

## `backend\routes\__init__.py`

```python

```

---

## `backend\routes\auth_routes.py`

```python
from typing import Annotated

from fastapi import APIRouter, Cookie, Depends, HTTPException, Response

from .. import auth, config, database
from ..schemas import LoginRequest, ProfileUpdate, RegisterRequest, UserOut

router = APIRouter(prefix="/api", tags=["auth"])


@router.post("/register", response_model=UserOut, status_code=201)
def register(payload: RegisterRequest, response: Response):
    email = payload.email.lower()

    with database.get_conn() as connection:
        existing = connection.execute(
            "SELECT id FROM users WHERE email = ?", (email,)
        ).fetchone()
        if existing is not None:
            raise HTTPException(status_code=409, detail="Email already registered")

        cursor = connection.execute(
            "INSERT INTO users"
            " (name, email, password_hash, family_income, account_balance,"
            "  used_platform, created_at)"
            " VALUES (?, ?, ?, ?, ?, ?, ?)",
            (
                payload.name.strip(),
                email,
                auth.hash_password(payload.password),
                payload.family_income,
                payload.account_balance,
                int(payload.used_platform),
                auth.utc_now_iso(),
            ),
        )
        user_id = cursor.lastrowid
        token = auth.create_session(connection, user_id)
        row = connection.execute(
            "SELECT * FROM users WHERE id = ?", (user_id,)
        ).fetchone()

    auth.set_session_cookie(response, token)
    return auth.public_user(row)


@router.post("/login", response_model=UserOut)
def login(payload: LoginRequest, response: Response):
    with database.get_conn() as connection:
        row = connection.execute(
            "SELECT * FROM users WHERE email = ?", (payload.email.lower(),)
        ).fetchone()

        if row is None or not auth.verify_password(
            payload.password, row["password_hash"]
        ):
            raise HTTPException(status_code=401, detail="Invalid email or password")

        token = auth.create_session(connection, row["id"])

    auth.set_session_cookie(response, token)
    return auth.public_user(row)


@router.post("/logout")
def logout(
    response: Response,
    session_token: Annotated[
        str | None, Cookie(alias=config.SESSION_COOKIE)
    ] = None,
):
    if session_token:
        with database.get_conn() as connection:
            connection.execute(
                "DELETE FROM sessions WHERE token = ?", (session_token,)
            )

    auth.clear_session_cookie(response)
    return {"ok": True}


@router.get("/me", response_model=UserOut)
def me(user: dict = Depends(auth.get_current_user)):
    return auth.public_user(user)


@router.patch("/me", response_model=UserOut)
def update_me(payload: ProfileUpdate, user: dict = Depends(auth.get_current_user)):
    changes = payload.model_dump(exclude_unset=True)
    if changes:
        assignments = ", ".join(f"{field} = ?" for field in changes)
        with database.get_conn() as connection:
            connection.execute(
                f"UPDATE users SET {assignments} WHERE id = ?",
                (*changes.values(), user["id"]),
            )

    with database.get_conn() as connection:
        row = connection.execute(
            "SELECT * FROM users WHERE id = ?", (user["id"],)
        ).fetchone()
    return auth.public_user(row)
```

---

## `backend\routes\insights_routes.py`

```python
from fastapi import APIRouter, Depends, HTTPException

from .. import auth, database
from ..schemas import RiskQuizSubmission, SimulatorRequest
from ..services import (
    insights_service,
    risk_profile_service,
    simulator_service,
)

router = APIRouter(prefix="/api", tags=["insights"])


@router.get("/insights/health")
def portfolio_health(user: dict = Depends(auth.get_current_user)):
    with database.get_conn() as connection:
        return insights_service.health(connection, user["id"])


@router.get("/insights/data-quality")
def data_quality(user: dict = Depends(auth.get_current_user)):
    with database.get_conn() as connection:
        return insights_service.data_quality(connection)


@router.post("/simulator/what-if")
def what_if(payload: SimulatorRequest, user: dict = Depends(auth.get_current_user)):
    with database.get_conn() as connection:
        try:
            return simulator_service.simulate(
                connection, user["id"], payload.allocations
            )
        except ValueError as error:
            raise HTTPException(status_code=422, detail=str(error)) from error


@router.get("/risk-profile/questions")
def risk_questions(user: dict = Depends(auth.get_current_user)):
    return risk_profile_service.questionnaire()


@router.post("/risk-profile/quiz")
def risk_quiz(
    payload: RiskQuizSubmission,
    user: dict = Depends(auth.get_current_user),
):
    try:
        result = risk_profile_service.grade(payload.answers)
    except risk_profile_service.RiskQuizError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error

    with database.get_conn() as connection:
        connection.execute(
            "UPDATE users SET risk_profile = ? WHERE id = ?",
            (result["risk_profile"], user["id"]),
        )
        row = connection.execute(
            "SELECT * FROM users WHERE id = ?", (user["id"],)
        ).fetchone()

    return {**result, "user": auth.public_user(row)}
```

---

## `backend\routes\journal_routes.py`

```python
from fastapi import APIRouter, Depends, Query

from .. import auth, database
from ..services import journal_service

router = APIRouter(prefix="/api/journal", tags=["journal"])


@router.get("")
def list_journal(
    limit: int = Query(default=50, ge=1, le=200),
    user: dict = Depends(auth.get_current_user),
):
    with database.get_conn() as connection:
        entries = journal_service.list_entries(connection, user["id"], limit)
    return {"count": len(entries), "entries": entries}
```

---

## `backend\routes\learning_routes.py`

```python
from fastapi import APIRouter, Depends, HTTPException

from .. import auth, database
from ..schemas import QuizSubmission
from ..services import learning_service

router = APIRouter(prefix="/api/learning", tags=["learning"])


@router.get("/topics")
def list_topics(user: dict = Depends(auth.get_current_user)):
    with database.get_conn() as connection:
        topics = learning_service.list_topics(connection, user["id"])
    return {"count": len(topics), "topics": topics}


@router.get("/progress")
def progress(user: dict = Depends(auth.get_current_user)):
    with database.get_conn() as connection:
        return learning_service.progress_summary(connection, user["id"])


@router.get("/topics/{topic_id}")
def topic_detail(topic_id: str, user: dict = Depends(auth.get_current_user)):
    with database.get_conn() as connection:
        topic = learning_service.get_topic(connection, user["id"], topic_id)
    if topic is None:
        raise HTTPException(status_code=404, detail="Topic not found")
    return topic


@router.post("/topics/{topic_id}/quiz")
def submit_quiz(
    topic_id: str,
    payload: QuizSubmission,
    user: dict = Depends(auth.get_current_user),
):
    if topic_id not in learning_service.TOPIC_BY_ID:
        raise HTTPException(status_code=404, detail="Topic not found")

    with database.get_conn() as connection:
        try:
            return learning_service.grade_quiz(
                connection,
                user["id"],
                topic_id,
                payload.answers,
                auth.utc_now_iso(),
            )
        except learning_service.QuizValidationError as error:
            raise HTTPException(status_code=422, detail=str(error)) from error
```

---

## `backend\routes\model_routes.py`

```python
from fastapi import APIRouter, Depends, HTTPException

from .. import auth, database
from ..services.model_training_service import train_random_forest

router = APIRouter(prefix="/api/models", tags=["models"])


@router.post("/random-forest/train")
def train_random_forest_model(user: dict = Depends(auth.get_current_user)):
    del user
    try:
        with database.get_conn() as connection:
            return train_random_forest(connection)
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error
```

---

## `backend\routes\nlp_routes.py`

```python
from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field

from .. import auth, database
from ..nlp import answer_query, extract_entities, extract_intent, news_for, sentiment, subword_tokenize, tokenize

router = APIRouter(prefix="/api/nlp", tags=["nlp"])


class TokenizeRequest(BaseModel):
    text: str = Field(default="", max_length=10000)


class QueryRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=1000)


@router.post("/tokenize")
def tokenize_text(payload: TokenizeRequest):
    text = payload.text
    return {
        "text": text,
        "tokens": tokenize(text, remove_stopwords=True),
        "raw_tokens": tokenize(text, remove_stopwords=False),
        "subwords": subword_tokenize(text),
        "sentiment": sentiment(text),
    }


@router.get("/news/{symbol}")
def stock_news(symbol: str, user: dict = Depends(auth.get_current_user)):
    key = symbol.strip().upper()
    with database.get_conn() as connection:
        row = connection.execute(
            "SELECT symbol, company_name, sector FROM stocks WHERE symbol = ?",
            (key,),
        ).fetchone()
    company_name = row["company_name"] if row else key
    return news_for(key, company_name)


@router.post("/query")
def nlp_query(payload: QueryRequest, user: dict = Depends(auth.get_current_user)):
    with database.get_conn() as connection:
        stocks = connection.execute(
            "SELECT symbol, sector FROM stocks ORDER BY symbol"
        ).fetchall()
        known_symbols = [row["symbol"] for row in stocks]
        known_sectors = sorted({row["sector"] for row in stocks})
        entities = extract_entities(payload.question, known_symbols, known_sectors)
        intent = extract_intent(payload.question, entities)
        result = answer_query(connection, user, payload.question)
    return {"preview_entities": entities, "preview_intent": intent, **result}
```

---

## `backend\routes\portfolio_routes.py`

```python
from fastapi import APIRouter, Depends, HTTPException

from .. import auth, database
from ..schemas import HoldingCreate
from ..services import journal_service, portfolio_service, stock_service

router = APIRouter(prefix="/api", tags=["portfolio"])


@router.get("/portfolio")
def get_portfolio(user: dict = Depends(auth.get_current_user)):
    with database.get_conn() as connection:
        return portfolio_service.build_portfolio(connection, user["id"])


@router.get("/holdings")
def list_holdings(user: dict = Depends(auth.get_current_user)):
    with database.get_conn() as connection:
        portfolio = portfolio_service.build_portfolio(connection, user["id"])
    return {"count": portfolio["count"], "holdings": portfolio["holdings"]}


@router.post("/holdings", status_code=201)
def add_holding(
    payload: HoldingCreate,
    user: dict = Depends(auth.get_current_user),
):
    stock = stock_service.get_stock(payload.symbol)
    if stock is None:
        raise HTTPException(status_code=404, detail="Stock not found in dataset")

    with database.get_conn() as connection:
        created_at = auth.utc_now_iso()
        portfolio_service.add_holding(
            connection,
            user["id"],
            stock["symbol"],
            payload.quantity,
            payload.purchase_price,
            payload.purchase_date.isoformat(),
            created_at,
        )
        journal_service.log(
            connection,
            user["id"],
            "buy",
            stock["symbol"],
            payload.quantity,
            payload.purchase_price,
            payload.note,
            created_at,
        )
        return portfolio_service.build_portfolio(connection, user["id"])


@router.delete("/holdings/{symbol}")
def delete_holding(symbol: str, user: dict = Depends(auth.get_current_user)):
    normalized = symbol.strip().upper()
    with database.get_conn() as connection:
        existing = connection.execute(
            "SELECT quantity, purchase_price FROM holdings"
            " WHERE user_id = ? AND symbol = ?",
            (user["id"], normalized),
        ).fetchone()
        if existing is None:
            raise HTTPException(status_code=404, detail="Holding not found")

        created_at = auth.utc_now_iso()
        connection.execute(
            "DELETE FROM holdings WHERE user_id = ? AND symbol = ?",
            (user["id"], normalized),
        )
        journal_service.log(
            connection,
            user["id"],
            "remove",
            normalized,
            existing["quantity"],
            existing["purchase_price"],
            None,
            created_at,
        )
        return portfolio_service.build_portfolio(connection, user["id"])
```

---

## `backend\routes\recommendation_routes.py`

```python
from fastapi import APIRouter, Depends, HTTPException, Query

from .. import auth, database
from ..services import recommendation_service

router = APIRouter(prefix="/api", tags=["recommendations"])


@router.get("/recommendations")
def get_recommendations(
    limit: int = Query(default=5, ge=1, le=10),
    user: dict = Depends(auth.get_current_user),
):
    with database.get_conn() as connection:
        result = recommendation_service.build_recommendations(connection, user, limit)
        created_at = auth.utc_now_iso()
        recommendation_service.save_recommendations(
            connection, user["id"], result["recommendations"], created_at
        )

    return {"generated_at": created_at, **result}


@router.get("/recommendations/explain/{symbol}")
def explain_recommendation(
    symbol: str,
    user: dict = Depends(auth.get_current_user),
):
    with database.get_conn() as connection:
        explanation = recommendation_service.explain(connection, user, symbol)
    if explanation is None:
        raise HTTPException(status_code=404, detail="Stock not found in dataset")
    return explanation
```

---

## `backend\routes\risk_routes.py`

```python
from fastapi import APIRouter, Depends

from .. import auth, database
from ..services import risk_service

router = APIRouter(prefix="/api/risk", tags=["risk"])


@router.get("")
def get_risk(user: dict = Depends(auth.get_current_user)):
    with database.get_conn() as connection:
        analysis = risk_service.analyze(connection, user["id"])
        risk_service.save_alerts(
            connection, user["id"], analysis["alerts"], auth.utc_now_iso()
        )
    return analysis


@router.get("/alerts")
def list_alerts(user: dict = Depends(auth.get_current_user)):
    with database.get_conn() as connection:
        rows = connection.execute(
            "SELECT alert_type, severity, message, created_at FROM risk_alerts"
            " WHERE user_id = ? ORDER BY id",
            (user["id"],),
        ).fetchall()
    return {"count": len(rows), "alerts": [dict(row) for row in rows]}
```

---

## `backend\routes\stock_routes.py`

```python
from fastapi import APIRouter, HTTPException, Query

from .. import database
from ..services import comparison_service, novelty_service, stock_service

router = APIRouter(prefix="/api/stocks", tags=["stocks"])


@router.get("")
def list_stocks():
    stocks = stock_service.all_stocks()
    return {"count": len(stocks), "stocks": stocks}


@router.get("/search")
def search_stocks(
    q: str = Query(min_length=1, max_length=80),
    limit: int = Query(default=10, ge=1, le=50),
):
    results = stock_service.search_stocks(q, limit)
    return {"query": q, "count": len(results), "results": results}


@router.get("/compare")
def compare_stocks(symbols: str = Query(min_length=3, max_length=60)):
    requested = [symbol for symbol in symbols.split(",") if symbol.strip()]
    with database.get_conn() as connection:
        try:
            return comparison_service.compare(connection, requested)
        except ValueError as error:
            raise HTTPException(status_code=422, detail=str(error)) from error


@router.get("/{symbol}")
def stock_detail(symbol: str):
    stock = stock_service.get_stock(symbol)
    if stock is None:
        raise HTTPException(status_code=404, detail="Stock not found")

    with database.get_conn() as connection:
        latest = connection.execute(
            "SELECT date, close, volume FROM price_history"
            " WHERE symbol = ? ORDER BY date DESC LIMIT 1",
            (stock["symbol"],),
        ).fetchone()
        totals = connection.execute(
            "SELECT COUNT(*) AS total FROM price_history WHERE symbol = ?",
            (stock["symbol"],),
        ).fetchone()

    return {
        **stock,
        "latest_price": dict(latest) if latest else None,
        "history_rows": totals["total"],
    }


@router.get("/{symbol}/history")
def stock_history(
    symbol: str,
    limit: int = Query(default=260, ge=10, le=3000),
):
    stock = stock_service.get_stock(symbol)
    if stock is None:
        raise HTTPException(status_code=404, detail="Stock not found")

    with database.get_conn() as connection:
        rows = connection.execute(
            "SELECT date, close, volume FROM price_history"
            " WHERE symbol = ? ORDER BY date DESC LIMIT ?",
            (stock["symbol"], limit),
        ).fetchall()

    history = [dict(row) for row in reversed(rows)]
    return {
        "symbol": stock["symbol"],
        "company_name": stock["company_name"],
        "count": len(history),
        "history": history,
    }


@router.get("/{symbol}/novelty")
def stock_novelty(
    symbol: str,
    threshold: float = Query(default=3.0, ge=0.5, le=10.0),
    limit: int = Query(default=20, ge=1, le=3000),
):
    stock = stock_service.get_stock(symbol)
    if stock is None:
        raise HTTPException(status_code=404, detail="Stock not found")

    with database.get_conn() as connection:
        return novelty_service.detect_anomalies(
            connection, stock["symbol"], threshold=threshold, limit=limit
        )
```

---

## `backend\routes\watchlist_routes.py`

```python
from fastapi import APIRouter, Depends, HTTPException

from .. import auth, database
from ..schemas import WatchlistCreate
from ..services import stock_service, watchlist_service

router = APIRouter(prefix="/api/watchlist", tags=["watchlist"])


@router.get("")
def list_watchlist(user: dict = Depends(auth.get_current_user)):
    with database.get_conn() as connection:
        items = watchlist_service.list_items(connection, user["id"])
    return {"count": len(items), "items": items}


@router.post("", status_code=201)
def add_watchlist(
    payload: WatchlistCreate,
    user: dict = Depends(auth.get_current_user),
):
    if stock_service.get_stock(payload.symbol) is None:
        raise HTTPException(status_code=404, detail="Stock not found in dataset")

    with database.get_conn() as connection:
        result = watchlist_service.add(
            connection,
            user["id"],
            payload.symbol,
            auth.utc_now_iso(),
        )
        items = watchlist_service.list_items(connection, user["id"])
    return {"added": result["added"], "count": len(items), "items": items}


@router.delete("/{symbol}")
def remove_watchlist(symbol: str, user: dict = Depends(auth.get_current_user)):
    with database.get_conn() as connection:
        removed = watchlist_service.remove(
            connection, user["id"], symbol.strip().upper()
        )
        if not removed:
            raise HTTPException(status_code=404, detail="Not on watchlist")
        items = watchlist_service.list_items(connection, user["id"])
    return {"removed": True, "count": len(items), "items": items}
```

---

## `backend\schemas.py`

```python
from datetime import date
from typing import Literal

from pydantic import BaseModel, EmailStr, Field, field_validator


class RegisterRequest(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    email: EmailStr
    password: str = Field(min_length=8)
    family_income: float = Field(ge=0)
    account_balance: float = Field(ge=0)
    used_platform: bool = False

    @field_validator("password")
    @classmethod
    def password_within_bcrypt_limit(cls, value: str) -> str:
        if len(value.encode("utf-8")) > 72:
            raise ValueError("Password must be at most 72 bytes")
        return value


class LoginRequest(BaseModel):
    email: EmailStr
    password: str

    @field_validator("password")
    @classmethod
    def password_within_bcrypt_limit(cls, value: str) -> str:
        if len(value.encode("utf-8")) > 72:
            raise ValueError("Password must be at most 72 bytes")
        return value


class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    family_income: float
    account_balance: float
    used_platform: bool
    experience_level: str | None = None
    risk_profile: str | None = None


class HoldingCreate(BaseModel):
    symbol: str = Field(min_length=1, max_length=10)
    quantity: float = Field(gt=0, le=1_000_000)
    purchase_price: float = Field(gt=0, le=1_000_000)
    purchase_date: date
    note: str | None = Field(default=None, max_length=280)

    @field_validator("symbol")
    @classmethod
    def normalize_symbol(cls, value: str) -> str:
        return value.strip().upper()

    @field_validator("purchase_date")
    @classmethod
    def purchase_date_not_future(cls, value: date) -> date:
        if value > date.today():
            raise ValueError("Purchase date cannot be in the future")
        return value


class QuizSubmission(BaseModel):
    answers: dict[str, int] = Field(min_length=1)


class RiskQuizSubmission(BaseModel):
    answers: dict[str, int] = Field(min_length=1)


class ProfileUpdate(BaseModel):
    experience_level: Literal["beginner", "intermediate", "advanced"] | None = None
    risk_profile: Literal["conservative", "moderate", "aggressive"] | None = None


class WatchlistCreate(BaseModel):
    symbol: str = Field(min_length=1, max_length=10)

    @field_validator("symbol")
    @classmethod
    def normalize_symbol(cls, value: str) -> str:
        return value.strip().upper()


class SimulatorRequest(BaseModel):
    allocations: dict[str, float] = Field(min_length=1, max_length=12)

    @field_validator("allocations")
    @classmethod
    def normalize_allocations(cls, value: dict[str, float]) -> dict[str, float]:
        cleaned: dict[str, float] = {}
        for symbol, amount in value.items():
            key = (symbol or "").strip().upper()
            if not key:
                raise ValueError("Every allocation needs a stock symbol")
            if not 0 < amount <= 1_000_000_000:
                raise ValueError(f"Allocation for {key} must be greater than zero")
            cleaned[key] = float(amount)
        return cleaned
```

---

## `backend\services\__init__.py`

```python

```

---

## `backend\services\comparison_service.py`

```python
import numpy as np

from .market_math import (
    annualized_return,
    annualized_volatility,
    daily_returns,
    load_price_series,
)
from .stock_service import get_stock


def _max_drawdown(pairs: list[tuple[str, float]]) -> float | None:
    if len(pairs) < 2:
        return None
    peak = pairs[0][1]
    worst = 0.0
    for _, close in pairs[1:]:
        if close > peak:
            peak = close
        elif peak > 0:
            drawdown = (peak - close) / peak
            worst = max(worst, drawdown)
    return worst * 100


def compare(connection, symbols: list[str]) -> dict:
    normalized = []
    for symbol in symbols:
        key = (symbol or "").strip().upper()
        if key and key not in normalized:
            normalized.append(key)

    if len(normalized) < 2:
        raise ValueError("Provide at least two different symbols")
    if len(normalized) > 5:
        raise ValueError("Compare up to five symbols at a time")

    unknown = [symbol for symbol in normalized if get_stock(symbol) is None]
    if unknown:
        raise ValueError(f"Unknown stock symbols: {', '.join(sorted(unknown))}")

    series = load_price_series(connection, normalized)
    returns = {symbol: daily_returns(series.get(symbol, [])) for symbol in normalized}

    missing = [symbol for symbol in normalized if len(series.get(symbol, [])) < 2]
    if missing:
        raise ValueError(f"Not enough price history for: {', '.join(missing)}")

    metrics = []
    for symbol in normalized:
        stock = get_stock(symbol)
        pairs = series[symbol]
        returns_for_symbol = returns[symbol]
        first_close = pairs[0][1]
        last_close = pairs[-1][1]
        growth = annualized_return(pairs)
        volatility = annualized_volatility(returns_for_symbol)
        values = list(returns_for_symbol.values())

        metrics.append(
            {
                "symbol": symbol,
                "company_name": stock["company_name"],
                "sector": stock["sector"],
                "rows": len(pairs),
                "first_date": pairs[0][0],
                "last_date": pairs[-1][0],
                "first_close": round(first_close, 2),
                "latest_close": round(last_close, 2),
                "period_return_percent": (
                    round((last_close / first_close - 1) * 100, 2)
                    if first_close > 0
                    else None
                ),
                "annualized_return_percent": (
                    round(growth * 100, 2) if growth is not None else None
                ),
                "volatility_percent": (
                    round(volatility * 100, 2) if volatility is not None else None
                ),
                "risk_adjusted_ratio": (
                    round(growth / volatility, 3)
                    if growth is not None
                    and volatility is not None
                    and volatility > 0
                    else None
                ),
                "max_drawdown_percent": (
                    round(_max_drawdown(pairs), 2)
                    if _max_drawdown(pairs) is not None
                    else None
                ),
                "best_day_percent": (
                    round(max(values) * 100, 2) if values else None
                ),
                "worst_day_percent": (
                    round(min(values) * 100, 2) if values else None
                ),
            }
        )

    aligned_dates = sorted(set.intersection(*(set(r) for r in returns.values())))
    matrix = None
    if len(aligned_dates) >= 2:
        observations = np.array(
            [
                [returns[symbol][date] for symbol in normalized]
                for date in aligned_dates
            ],
            dtype=float,
        )
        with np.errstate(invalid="ignore", divide="ignore"):
            correlation = np.corrcoef(observations, rowvar=False)
        if np.ndim(correlation) == 0:
            correlation = np.array([[1.0]])
        matrix = [
            [
                round(float(value), 3) if np.isfinite(value) else None
                for value in row
            ]
            for row in np.atleast_2d(correlation)
        ]

    return {
        "symbols": normalized,
        "metrics": metrics,
        "aligned_days": len(aligned_dates),
        "correlation": {"symbols": normalized, "matrix": matrix},
        "note": (
            "Comparison uses 2017 daily closes. Correlation is computed on"
            " overlapping trading days."
        ),
    }
```

---

## `backend\services\insights_service.py`

```python
from .portfolio_service import build_portfolio
from .risk_service import analyze as analyze_risk

HEALTH_WEIGHTS = {
    "diversification": 0.30,
    "concentration": 0.25,
    "sector": 0.25,
    "volatility": 0.20,
}


def _clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def _grade(score: float) -> str:
    if score >= 85:
        return "A"
    if score >= 70:
        return "B"
    if score >= 55:
        return "C"
    if score >= 40:
        return "D"
    return "F"


def _level(score: float) -> str:
    if score >= 80:
        return "excellent"
    if score >= 65:
        return "good"
    if score >= 50:
        return "fair"
    return "weak"


def health(connection, user_id: int) -> dict:
    portfolio = build_portfolio(connection, user_id)
    priced_count = portfolio["priced_count"]

    result = {
        "score": 0.0,
        "grade": "â€”",
        "level": "none",
        "summary": "Add priced holdings to calculate a portfolio health score.",
        "as_of": portfolio["as_of"],
        "priced_count": priced_count,
        "unpriced_count": portfolio["unpriced_count"],
        "risk_level": "none",
        "components": [],
        "tips": [],
    }

    if priced_count == 0:
        return result

    risk = analyze_risk(connection, user_id)
    effective = risk["effective_positions"]
    max_position = risk["max_position_percent"]
    largest_sector = (
        risk["sector_weights"][0]["weight_percent"] if risk["sector_weights"] else 0.0
    )
    volatility = risk["portfolio_volatility"]

    diversification = min(effective / 5.0, 1.0) * 100
    concentration = 100 * (1 - _clamp((max_position - 15) / 35))
    sector = 100 * (1 - _clamp((largest_sector - 30) / 40))
    if volatility is None:
        volatility_score = 50.0
        volatility_detail = "Not enough aligned return data to measure volatility."
    else:
        volatility_score = 100 * (1 - _clamp((volatility - 15) / 20))
        volatility_detail = f"{volatility:.1f}% annualized portfolio volatility."

    components = [
        {
            "key": "diversification",
            "label": "Diversification",
            "score": round(diversification, 1),
            "weight": HEALTH_WEIGHTS["diversification"],
            "detail": (
                f"{effective:.1f} effective positions (HHI {risk['hhi']:.2f})."
            ),
            "tip": "Hold at least five roughly equal positions to spread risk.",
        },
        {
            "key": "concentration",
            "label": "Position concentration",
            "score": round(concentration, 1),
            "weight": HEALTH_WEIGHTS["concentration"],
            "detail": (
                f"Largest position {max_position:.1f}%"
                f" ({risk['max_position_symbol']})."
            ),
            "tip": "Keep any single stock below 25% of the portfolio.",
        },
        {
            "key": "sector",
            "label": "Sector balance",
            "score": round(sector, 1),
            "weight": HEALTH_WEIGHTS["sector"],
            "detail": f"Largest sector {largest_sector:.1f}% of the portfolio.",
            "tip": "Keep the largest sector under 35% by adding other sectors.",
        },
        {
            "key": "volatility",
            "label": "Volatility",
            "score": round(volatility_score, 1),
            "weight": HEALTH_WEIGHTS["volatility"],
            "detail": volatility_detail,
            "tip": "Blend lower-volatility holdings to reduce annualized swings.",
        },
    ]

    score = sum(
        component["score"] * component["weight"] for component in components
    )
    weakest = min(components, key=lambda component: component["score"])
    tips = [
        component["tip"]
        for component in sorted(components, key=lambda item: item["score"])
        if component["score"] < 70
    ][:3]

    result.update(
        {
            "score": round(score, 1),
            "grade": _grade(score),
            "level": _level(score),
            "risk_level": risk["risk_level"],
            "components": components,
            "tips": tips
            or [
                "No weak spots detected. Keep monitoring diversification as you add positions."
            ],
            "summary": (
                f"Health is {_level(score)} at {score:.0f}/100."
                f" Weakest area: {weakest['label'].lower()} ({weakest['score']:.0f}/100)."
            ),
        }
    )
    return result


def data_quality(connection) -> dict:
    latest = connection.execute(
        "SELECT MAX(date) AS latest_date, MIN(date) AS first_date,"
        " COUNT(DISTINCT date) AS trading_days FROM price_history"
    ).fetchone()

    rows = connection.execute(
        "SELECT s.symbol, s.company_name, s.sector,"
        " COUNT(p.id) AS rows,"
        " COUNT(DISTINCT p.date) AS distinct_dates,"
        " MIN(p.date) AS first_date,"
        " MAX(p.date) AS last_date,"
        " SUM(CASE WHEN p.close IS NULL OR p.close <= 0 THEN 1 ELSE 0 END)"
        "  AS invalid_closes"
        " FROM stocks s LEFT JOIN price_history p ON p.symbol = s.symbol"
        " GROUP BY s.symbol, s.company_name, s.sector"
        " ORDER BY s.symbol"
    ).fetchall()

    expected = latest["trading_days"] or 0
    symbols = []
    complete = 0
    for row in rows:
        missing = max(expected - row["distinct_dates"], 0)
        gaps = max(row["rows"] - row["distinct_dates"], 0)
        invalid = row["invalid_closes"] or 0
        is_complete = (
            row["rows"] > 0 and missing == 0 and gaps == 0 and invalid == 0
        )
        complete += 1 if is_complete else 0
        symbols.append(
            {
                "symbol": row["symbol"],
                "company_name": row["company_name"],
                "sector": row["sector"],
                "rows": row["rows"],
                "missing_days": missing,
                "duplicate_rows": gaps,
                "invalid_closes": invalid,
                "first_date": row["first_date"],
                "last_date": row["last_date"],
                "complete": is_complete,
            }
        )

    issues = [
        item for item in symbols if not item["complete"]
    ]

    return {
        "first_date": latest["first_date"],
        "latest_date": latest["latest_date"],
        "trading_days": expected,
        "total_symbols": len(symbols),
        "complete_symbols": complete,
        "incomplete_symbols": len(symbols) - complete,
        "symbols": symbols,
        "issues": issues[:20],
        "note": (
            "Quality checks compare each symbol against the dataset's full"
            " trading calendar. Historical 2017 data."
        ),
    }
```

---

## `backend\services\journal_service.py`

```python
def log(
    connection,
    user_id: int,
    action: str,
    symbol: str,
    quantity: float | None,
    price: float | None,
    note: str | None,
    created_at: str,
) -> None:
    cleaned = (note or "").strip() or None
    connection.execute(
        "INSERT INTO journal"
        " (user_id, action, symbol, quantity, price, note, created_at)"
        " VALUES (?, ?, ?, ?, ?, ?, ?)",
        (user_id, action, symbol, quantity, price, cleaned, created_at),
    )


def list_entries(connection, user_id: int, limit: int = 50) -> list[dict]:
    rows = connection.execute(
        "SELECT j.id, j.action, j.symbol, j.quantity, j.price, j.note,"
        " j.created_at, s.company_name, s.sector"
        " FROM journal j LEFT JOIN stocks s ON s.symbol = j.symbol"
        " WHERE j.user_id = ? ORDER BY j.id DESC LIMIT ?",
        (user_id, limit),
    ).fetchall()
    return [dict(row) for row in rows]
```

---

## `backend\services\learning_service.py`

```python
PASS_SCORE = 60.0

TOPICS = [
    {
        "id": "stock-basics",
        "title": "What a share actually is",
        "level": "beginner",
        "summary": "Ownership, prices, and what a historical dataset can and cannot tell you.",
        "lesson": [
            "A stock, or share, is a unit of ownership in a company. If a company has issued 1,000 shares and you own 10, you own 1% of it, including a claim on its future profits.",
            "A stock's price is the last price a buyer and seller agreed on. It changes whenever expectations about the company or the market change, which is why prices move even on days when nothing about the business changed.",
            "This project uses daily prices from 2017. Every number you see is historical: it can teach you patterns and risk, but it cannot tell you what will happen tomorrow.",
        ],
        "questions": [
            {
                "id": "q1",
                "prompt": "What does owning one share of a company represent?",
                "options": [
                    "A loan you made to the company",
                    "A unit of ownership in the company",
                    "A guarantee of fixed monthly income",
                ],
                "answer": 1,
                "explanation": "Shares are equity: each one is a small ownership stake that can rise or fall with the business.",
            },
            {
                "id": "q2",
                "prompt": "What usually makes a stock's price change from day to day?",
                "options": [
                    "The company's dividend schedule only",
                    "Changes in what buyers and sellers expect",
                    "The number of shares printed on paper",
                ],
                "answer": 1,
                "explanation": "Prices move because expectations change. Every trade records a new agreed price between a buyer and a seller.",
            },
            {
                "id": "q3",
                "prompt": "What does the 2017 dataset in this project let you do?",
                "options": [
                    "Predict next year's exact prices",
                    "Study historical risk and return patterns",
                    "Read today's live market quotes",
                ],
                "answer": 1,
                "explanation": "The dataset is historical. It supports analysis of risk and return, not forecasting or live quotes.",
            },
        ],
    },
    {
        "id": "risk-return",
        "title": "Risk and return",
        "level": "beginner",
        "summary": "Why volatility matters and how annualized numbers are computed.",
        "lesson": [
            "Return measures how much an investment gained or lost. Volatility measures how much its returns bounce around their average, so higher volatility means a wider range of possible outcomes.",
            "Annualizing scales a daily or monthly figure to a one-year basis. Volatility scales with the square root of time, which is why the daily standard deviation is multiplied by about 15.87 (the square root of 252 trading days).",
            "Risk and return usually travel together: assets with higher expected returns tend to demand larger swings. A high return with low volatility is attractive, which is exactly what a risk-adjusted ratio looks for.",
        ],
        "questions": [
            {
                "id": "q1",
                "prompt": "What does volatility describe?",
                "options": [
                    "The average dividend a stock pays",
                    "How much returns move around their average",
                    "The number of shares traded each day",
                ],
                "answer": 1,
                "explanation": "Volatility is the standard deviation of returns. It measures dispersion, not direction.",
            },
            {
                "id": "q2",
                "prompt": "Which stock is riskier by volatility alone?",
                "options": [
                    "One with 12% annualized volatility",
                    "One with 30% annualized volatility",
                    "They are equally risky",
                ],
                "answer": 1,
                "explanation": "A 30% annualized volatility means a much wider swing in returns than 12%.",
            },
            {
                "id": "q3",
                "prompt": "Why do we annualize volatility?",
                "options": [
                    "To make it comparable across time windows",
                    "To guarantee future returns",
                    "To remove the effect of dividends",
                ],
                "answer": 0,
                "explanation": "Annualizing puts figures measured over different periods on the same one-year scale so they can be compared.",
            },
        ],
    },
    {
        "id": "diversification",
        "title": "Diversification and concentration",
        "level": "beginner",
        "summary": "Correlation, HHI, and why spreading money lowers risk.",
        "lesson": [
            "Diversification means spreading money across assets that do not all move together. Two oil stocks tend to fall at the same time; an oil stock and a software stock often do not.",
            "Correlation captures that co-movement. Combining assets with low or negative correlation can lower portfolio volatility without giving up as much return, which is why the covariance formula matters.",
            "Concentration is the opposite. The Herfindahl-Hirschman Index (HHI) squares each position's weight and sums them: 1.0 means a single holding, while smaller values mean a more balanced portfolio. Effective positions equal 1 / HHI.",
        ],
        "questions": [
            {
                "id": "q1",
                "prompt": "What is diversification?",
                "options": [
                    "Putting all your money in the best-performing stock",
                    "Spreading money across assets that do not move together",
                    "Only buying stocks from one sector",
                ],
                "answer": 1,
                "explanation": "Diversification spreads exposure so that one bad outcome does not dominate the whole portfolio.",
            },
            {
                "id": "q2",
                "prompt": "An HHI close to zero suggests what?",
                "options": [
                    "A very concentrated portfolio",
                    "A more evenly spread portfolio",
                    "A portfolio with no stocks",
                ],
                "answer": 1,
                "explanation": "HHI is the sum of squared weights. Many small weights produce a value near zero.",
            },
            {
                "id": "q3",
                "prompt": "If HHI is 0.25, how many effective positions does that imply?",
                "options": ["2", "4", "25"],
                "answer": 1,
                "explanation": "Effective positions are 1 / 0.25 = 4, meaning the risk behaves like four equal-sized holdings.",
            },
        ],
    },
    {
        "id": "reading-recommendations",
        "title": "Reading recommendations critically",
        "level": "beginner",
        "summary": "Risk-adjusted ratios, concentration penalties, and honest limits.",
        "lesson": [
            "The recommendation engine ranks stocks by a risk-adjusted ratio: annualized return divided by annualized volatility. A higher ratio means more return for each unit of risk taken.",
            "The score also drops by 25% when a stock's sector already makes up half or more of your portfolio. The goal is to avoid doubling down on exposure you already have.",
            "These rankings describe 2017 history. They are educational signals, not forecasts, and they do not account for news, valuation, dividends, or your personal goals.",
        ],
        "questions": [
            {
                "id": "q1",
                "prompt": "A higher risk-adjusted ratio means what?",
                "options": [
                    "More return per unit of risk",
                    "Guaranteed profits",
                    "The stock pays no dividends",
                ],
                "answer": 0,
                "explanation": "The ratio divides return by volatility, so a larger value means more return for the same amount of risk.",
            },
            {
                "id": "q2",
                "prompt": "Why does the engine penalize an overweight sector?",
                "options": [
                    "To make the list longer",
                    "To avoid adding to concentration you already have",
                    "Because those stocks are always overpriced",
                ],
                "answer": 1,
                "explanation": "A sector penalty discourages recommendations that would deepen an existing concentration.",
            },
            {
                "id": "q3",
                "prompt": "The recommendations are best described as what?",
                "options": [
                    "Guaranteed future prices",
                    "Historical, educational analysis",
                    "Live trading signals",
                ],
                "answer": 1,
                "explanation": "They summarize historical risk and return patterns and explicitly are not forecasts.",
            },
        ],
    },
]

TOPIC_BY_ID = {topic["id"]: topic for topic in TOPICS}


class QuizValidationError(ValueError):
    pass


def _progress_row(connection, user_id: int, topic_id: str):
    return connection.execute(
        "SELECT quiz_score, completed_at FROM learning_progress"
        " WHERE user_id = ? AND topic_id = ?",
        (user_id, topic_id),
    ).fetchone()


def _status(entry) -> dict:
    return {
        "best_score": entry["quiz_score"] if entry else None,
        "completed_at": entry["completed_at"] if entry else None,
        "passed": bool(entry and entry["completed_at"]),
    }


def list_topics(connection, user_id: int) -> list[dict]:
    rows = connection.execute(
        "SELECT topic_id, quiz_score, completed_at FROM learning_progress"
        " WHERE user_id = ?",
        (user_id,),
    ).fetchall()
    progress = {row["topic_id"]: row for row in rows}

    return [
        {
            "id": topic["id"],
            "title": topic["title"],
            "level": topic["level"],
            "summary": topic["summary"],
            "question_count": len(topic["questions"]),
            **_status(progress.get(topic["id"])),
        }
        for topic in TOPICS
    ]


def get_topic(connection, user_id: int, topic_id: str) -> dict | None:
    topic = TOPIC_BY_ID.get(topic_id)
    if topic is None:
        return None

    entry = _progress_row(connection, user_id, topic_id)
    return {
        "id": topic["id"],
        "title": topic["title"],
        "level": topic["level"],
        "summary": topic["summary"],
        "lesson": list(topic["lesson"]),
        "questions": [
            {
                "id": question["id"],
                "prompt": question["prompt"],
                "options": list(question["options"]),
            }
            for question in topic["questions"]
        ],
        "question_count": len(topic["questions"]),
        **_status(entry),
    }


def grade_quiz(
    connection,
    user_id: int,
    topic_id: str,
    answers: dict[str, int],
    completed_at_now: str,
) -> dict:
    topic = TOPIC_BY_ID[topic_id]
    question_ids = [question["id"] for question in topic["questions"]]

    if set(answers) != set(question_ids):
        raise QuizValidationError("Answer every question exactly once")

    for question in topic["questions"]:
        selected = answers[question["id"]]
        if not 0 <= selected < len(question["options"]):
            raise QuizValidationError(
                f"Option out of range for question {question['id']}"
            )

    feedback = []
    correct_count = 0
    for question in topic["questions"]:
        selected = answers[question["id"]]
        is_correct = selected == question["answer"]
        correct_count += 1 if is_correct else 0
        feedback.append(
            {
                "question_id": question["id"],
                "selected": selected,
                "correct": is_correct,
                "correct_option": question["answer"],
                "explanation": question["explanation"],
            }
        )

    total = len(topic["questions"])
    score = round(correct_count / total * 100, 2)
    passed = score >= PASS_SCORE

    entry = _progress_row(connection, user_id, topic_id)
    previous_best = entry["quiz_score"] if entry else None
    best_score = score if previous_best is None else max(previous_best, score)
    completed_at = entry["completed_at"] if entry else None
    if completed_at is None and passed:
        completed_at = completed_at_now

    connection.execute(
        "INSERT INTO learning_progress"
        " (user_id, topic_id, quiz_score, completed_at)"
        " VALUES (?, ?, ?, ?)"
        " ON CONFLICT(user_id, topic_id) DO UPDATE SET"
        " quiz_score = excluded.quiz_score,"
        " completed_at = COALESCE(learning_progress.completed_at, excluded.completed_at)",
        (user_id, topic_id, best_score, completed_at),
    )

    return {
        "topic_id": topic_id,
        "score": score,
        "correct_count": correct_count,
        "total": total,
        "passed": passed,
        "pass_score": PASS_SCORE,
        "best_score": best_score,
        "completed_at": completed_at,
        "feedback": feedback,
    }


def progress_summary(connection, user_id: int) -> dict:
    topics = list_topics(connection, user_id)
    completed = [topic for topic in topics if topic["passed"]]
    scores = [
        topic["best_score"] for topic in topics if topic["best_score"] is not None
    ]

    return {
        "total_topics": len(topics),
        "completed_topics": len(completed),
        "average_best_score": (
            round(sum(scores) / len(scores), 2) if scores else 0.0
        ),
        "topics": topics,
    }
```

---

## `backend\services\market_math.py`

```python
from math import sqrt

import numpy as np

TRADING_DAYS = 252


def load_price_series(
    connection, symbols: list[str]
) -> dict[str, list[tuple[str, float]]]:
    if not symbols:
        return {}

    placeholders = ",".join("?" for _ in symbols)
    rows = connection.execute(
        "SELECT symbol, date, close FROM price_history"
        f" WHERE symbol IN ({placeholders}) ORDER BY symbol, date",
        tuple(symbols),
    ).fetchall()

    series = {}
    for row in rows:
        series.setdefault(row["symbol"], []).append((row["date"], row["close"]))
    return series


def daily_returns(pairs: list[tuple[str, float]]) -> dict[str, float]:
    returns = {}
    for (_, previous_close), (date, close) in zip(pairs, pairs[1:]):
        if previous_close > 0:
            returns[date] = close / previous_close - 1.0
    return returns


def annualized_volatility(returns: dict[str, float]) -> float | None:
    if len(returns) < 2:
        return None
    values = np.fromiter(returns.values(), dtype=float)
    return float(np.std(values, ddof=1)) * sqrt(TRADING_DAYS)


def annualized_return(pairs: list[tuple[str, float]]) -> float | None:
    if len(pairs) < 2:
        return None

    first_close = pairs[0][1]
    last_close = pairs[-1][1]
    periods = len(pairs) - 1
    if first_close <= 0 or periods <= 0:
        return None

    growth = last_close / first_close
    return growth ** (TRADING_DAYS / periods) - 1.0
```

---

## `backend\services\model_training_service.py`

```python
from datetime import datetime, timezone
import pickle
from pathlib import Path

import numpy as np

from .. import config
from ..algorithms.random_forest import RandomForestRegressor
from .market_math import daily_returns, load_price_series
from .random_forest_service import build_training_set

WINDOW = 5
N_ESTIMATORS = 100
MODEL_PATH = config.BACKEND_DIR / "data" / "random_forest_models.pkl"


def train_random_forest(connection) -> dict:
    stocks = connection.execute("SELECT symbol FROM stocks ORDER BY symbol").fetchall()
    symbols = [row["symbol"] for row in stocks]
    series = load_price_series(connection, symbols)

    actual_all = []
    predicted_all = []
    baseline_all = []
    trained_models = {}
    trained_symbols = 0

    for symbol in symbols:
        returns_by_date = daily_returns(series.get(symbol, []))
        returns = np.fromiter(returns_by_date.values(), dtype=float)
        X, y = build_training_set(returns, window=WINDOW)
        split = int(len(y) * 0.8)
        if split < max(WINDOW, 5) or split >= len(y):
            continue

        evaluation_model = RandomForestRegressor(
            n_estimators=N_ESTIMATORS,
            random_state=0,
        ).fit(X[:split], y[:split])
        actual = y[split:]
        predicted = evaluation_model.predict(X[split:])
        baseline = np.full_like(actual, float(np.mean(y[:split])))

        actual_all.extend(actual.tolist())
        predicted_all.extend(predicted.tolist())
        baseline_all.extend(baseline.tolist())

        # After chronological evaluation, fit the saved model on all available history.
        trained_models[symbol] = RandomForestRegressor(
            n_estimators=N_ESTIMATORS,
            random_state=0,
        ).fit(X, y)
        trained_symbols += 1

    if not actual_all or not trained_models:
        raise ValueError("Not enough historical price data to train the model")

    actual = np.asarray(actual_all, dtype=float)
    predicted = np.asarray(predicted_all, dtype=float)
    baseline = np.asarray(baseline_all, dtype=float)
    trained_at = datetime.now(timezone.utc).isoformat()

    artifact = {
        "trained_at": trained_at,
        "window": WINDOW,
        "n_estimators": N_ESTIMATORS,
        "symbols": trained_models,
    }
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = MODEL_PATH.with_suffix(".tmp")
    with temporary_path.open("wb") as handle:
        pickle.dump(artifact, handle, protocol=pickle.HIGHEST_PROTOCOL)
    temporary_path.replace(MODEL_PATH)

    model_mae = float(np.mean(np.abs(predicted - actual)))
    baseline_mae = float(np.mean(np.abs(baseline - actual)))
    return {
        "status": "trained",
        "trained_at": trained_at,
        "symbols_trained": trained_symbols,
        "holdout_windows": len(actual),
        "window": WINDOW,
        "n_estimators": N_ESTIMATORS,
        "model_mae": round(model_mae, 6),
        "baseline_mae": round(baseline_mae, 6),
        "direction_accuracy": round(
            float(np.mean(np.sign(predicted) == np.sign(actual))), 4
        ),
        "model_file": str(MODEL_PATH.relative_to(config.PROJECT_DIR)),
        "note": (
            "The evaluation uses the last 20% of 2017 return windows in date order. "
            "The saved models are then fit on all available history. Historical results "
            "are experimental and are not a forecast."
        ),
    }
```

---

## `backend\services\novelty_service.py`

```python
from math import sqrt

from .market_math import daily_returns, load_price_series

DEFAULT_THRESHOLD = 3.0


def _mean_std(values: list[float]) -> tuple[float, float]:
    n = len(values)
    if n == 0:
        return 0.0, 0.0
    mean = sum(values) / n
    if n < 2:
        return mean, 0.0
    variance = sum((value - mean) ** 2 for value in values) / (n - 1)
    return mean, sqrt(variance)


def novelty_scores(
    returns: list[tuple[str, float]], threshold: float = DEFAULT_THRESHOLD
) -> list[dict]:
    values = [value for _, value in returns]
    if len(values) < 3:
        return []

    mean, std = _mean_std(values)

    scores = []
    for label, value in returns:
        novelty = 0.0 if std == 0 else abs(value - mean) / std
        if value > 0:
            direction = "up"
        elif value < 0:
            direction = "down"
        else:
            direction = "flat"
        scores.append(
            {
                "label": label,
                "value_percent": round(value * 100, 4),
                "novelty_score": round(novelty, 4),
                "is_novel": novelty >= threshold,
                "direction": direction,
            }
        )
    return scores


def detect_anomalies(
    connection,
    symbol: str,
    threshold: float = DEFAULT_THRESHOLD,
    limit: int | None = None,
) -> dict:
    key = (symbol or "").strip().upper()
    series = load_price_series(connection, [key])
    pairs = series.get(key, [])
    daily = list(daily_returns(pairs).items())
    values = [value for _, value in daily]

    scored = novelty_scores(daily, threshold)
    novel = [item for item in scored if item["is_novel"]]
    novel.sort(key=lambda item: item["novelty_score"], reverse=True)
    if limit is not None:
        novel = novel[:limit]

    mean, std = _mean_std(values)

    return {
        "symbol": key,
        "observations": len(values),
        "threshold": threshold,
        "baseline_mean_daily_return_percent": (
            round(mean * 100, 4) if values else None
        ),
        "baseline_std_daily_return_percent": (
            round(std * 100, 4) if values else None
        ),
        "novel_count": len([item for item in scored if item["is_novel"]]),
        "novel_days": novel,
        "note": (
            "Novelty = |daily return - own average| / own standard deviation,"
            " computed on 2017 daily prices. Not a forecast."
        ),
    }
```

---

## `backend\services\portfolio_service.py`

```python
def latest_prices(connection, symbols: list[str]) -> dict[str, dict]:
    if not symbols:
        return {}

    placeholders = ",".join("?" for _ in symbols)
    rows = connection.execute(
        "SELECT symbol, date, close FROM ("
        "  SELECT symbol, date, close,"
        "    ROW_NUMBER() OVER (PARTITION BY symbol ORDER BY date DESC) AS rank"
        "  FROM price_history WHERE symbol IN (" + placeholders + ")"
        ") WHERE rank = 1",
        tuple(symbols),
    ).fetchall()

    return {
        row["symbol"]: {"date": row["date"], "close": row["close"]} for row in rows
    }


def add_holding(
    connection,
    user_id: int,
    symbol: str,
    quantity: float,
    purchase_price: float,
    purchase_date: str,
    created_at: str,
) -> None:
    existing = connection.execute(
        "SELECT * FROM holdings WHERE user_id = ? AND symbol = ?",
        (user_id, symbol),
    ).fetchone()

    if existing is None:
        connection.execute(
            "INSERT INTO holdings"
            " (user_id, symbol, quantity, purchase_price, purchase_date, created_at)"
            " VALUES (?, ?, ?, ?, ?, ?)",
            (user_id, symbol, quantity, purchase_price, purchase_date, created_at),
        )
        return

    new_quantity = existing["quantity"] + quantity
    new_price = (
        existing["quantity"] * existing["purchase_price"] + quantity * purchase_price
    ) / new_quantity
    opened_on = min(existing["purchase_date"], purchase_date)

    connection.execute(
        "UPDATE holdings SET quantity = ?, purchase_price = ?, purchase_date = ?"
        " WHERE id = ?",
        (new_quantity, new_price, opened_on, existing["id"]),
    )


def build_portfolio(connection, user_id: int) -> dict:
    holdings = [
        dict(row)
        for row in connection.execute(
            "SELECT h.symbol, s.company_name, s.sector, h.quantity,"
            " h.purchase_price, h.purchase_date"
            " FROM holdings h JOIN stocks s ON s.symbol = h.symbol"
            " WHERE h.user_id = ? ORDER BY h.symbol",
            (user_id,),
        ).fetchall()
    ]
    prices = latest_prices(connection, [holding["symbol"] for holding in holdings])

    items = []
    priced = []
    for holding in holdings:
        cost = holding["quantity"] * holding["purchase_price"]
        price = prices.get(holding["symbol"])

        item = {
            "symbol": holding["symbol"],
            "company_name": holding["company_name"],
            "sector": holding["sector"],
            "quantity": round(holding["quantity"], 4),
            "purchase_price": round(holding["purchase_price"], 2),
            "purchase_date": holding["purchase_date"],
            "priced": price is not None,
            "latest_close": None,
            "as_of": None,
            "market_value": None,
            "cost_basis": round(cost, 2),
            "unrealized_pl": None,
            "return_percent": None,
            "allocation_percent": 0.0,
        }

        if price is not None:
            market_value = holding["quantity"] * price["close"]
            profit = market_value - cost
            item.update(
                {
                    "latest_close": round(price["close"], 2),
                    "as_of": price["date"],
                    "market_value": round(market_value, 2),
                    "unrealized_pl": round(profit, 2),
                    "return_percent": round(profit / cost * 100, 2),
                }
            )
            priced.append(item)

        items.append(item)

    total_value = sum(item["market_value"] for item in priced)
    total_cost = sum(item["cost_basis"] for item in priced)
    total_pl = total_value - total_cost

    for item in priced:
        item["allocation_percent"] = round(item["market_value"] / total_value * 100, 2)

    return {
        "count": len(items),
        "priced_count": len(priced),
        "unpriced_count": len(items) - len(priced),
        "as_of": max((item["as_of"] for item in priced), default=None),
        "total_value": round(total_value, 2),
        "total_cost": round(total_cost, 2),
        "total_pl": round(total_pl, 2),
        "total_pl_percent": round(total_pl / total_cost * 100, 2) if total_cost else 0.0,
        "holdings": items,
    }
```

---

## `backend\services\random_forest_service.py`

```python
from __future__ import annotations
import pickle
from pathlib import Path

import numpy as np
from backend import config
from backend.algorithms.random_forest import RandomForestRegressor


MODEL_PATH = config.BACKEND_DIR / "data" / "random_forest_models.pkl"
def _daily_returns(closes: list[float]) -> np.ndarray:
    pairs = [
        (previous, current)
        for previous, current in zip(closes, closes[1:])
        if previous > 0
    ]
    if not pairs:
        return np.array([], dtype=float)
    return np.array([current / previous - 1.0 for previous, current in pairs])


def build_training_set(returns: np.ndarray, window: int = 5):
    if window < 1:
        raise ValueError("window must be >= 1")
    X, y = [], []
    for t in range(window, len(returns)):
        X.append(returns[t - window : t])
        y.append(returns[t])
    if not X:
        return np.empty((0, window)), np.array([], dtype=float)
    return np.array(X), np.array(y)


def predict_next_return(
    closes: list[float],
    window: int = 5,
    n_estimators: int = 100,
    max_depth: int | None = None,
    random_state: int | None = 0,
) -> float | None:
    returns = _daily_returns(closes)
    X, y = build_training_set(returns, window)
    if len(y) < max(window, 5):
        return None

    model = RandomForestRegressor(
        n_estimators=n_estimators,
        max_depth=max_depth,
        random_state=random_state,
    ).fit(X, y)

    prediction = model.predict(returns[-window:])[0]
    return float(prediction)


def predict_next_return_for_symbol(
    connection,
    symbol: str,
    window: int = 5,
    n_estimators: int = 100,
    max_depth: int | None = None,
    random_state: int | None = 0,
) -> float | None:
    rows = connection.execute(
        "SELECT close FROM price_history WHERE symbo-----------------------------l = ? ORDER BY date",
        (symbol,),
    ).fetchall()
    closes = [float(row["close"]) for row in rows]

    if MODEL_PATH.exists():
        with MODEL_PATH.open("rb") as handle:
            artifact = pickle.load(handle)
        model = artifact.get("symbols", {}).get(symbol.strip().upper())
        returns = _daily_returns(closes)
        if model is not None and len(returns) >= window:
            return float(model.predict(returns[-window:])[0])

    return predict_next_return(
        closes,
        window=window,
        n_estimators=n_estimators,
        max_depth=max_depth,
        random_state=random_state,
    )
```

---

## `backend\services\recommendation_service.py`

```python
from .market_math import (
    annualized_return,
    annualized_volatility,
    daily_returns,
    load_price_series,
)
from .portfolio_service import build_portfolio

RISK_PROFILES = {
    "conservative": 25.0,
    "moderate": 40.0,
    "aggressive": None,
}
PROFILE_ALIASES = {
    "beginner": "conservative",
    "conservative": "conservative",
    "intermediate": "moderate",
    "moderate": "moderate",
    "advanced": "aggressive",
    "aggressive": "aggressive",
}
SECTOR_OVERWEIGHT = 50.0
SECTOR_PENALTY = 0.75


def profile_for(user: dict) -> str:
    risk = (user.get("risk_profile") or "").strip().lower()
    if risk in RISK_PROFILES:
        return risk
    experience = (user.get("experience_level") or "").strip().lower()
    return PROFILE_ALIASES.get(experience, "moderate")


def _sector_weights(portfolio: dict) -> dict[str, float]:
    totals: dict[str, float] = {}
    for holding in portfolio["holdings"]:
        sector = holding["sector"]
        totals[sector] = totals.get(sector, 0.0) + holding["allocation_percent"]
    return totals


def _evaluate(connection, user: dict) -> dict:
    profile = profile_for(user)
    volatility_cap = RISK_PROFILES[profile]

    portfolio = build_portfolio(connection, user["id"])
    sector_weights = _sector_weights(portfolio)
    held_symbols = {holding["symbol"] for holding in portfolio["holdings"]}

    stocks = connection.execute(
        "SELECT symbol, company_name, sector FROM stocks ORDER BY symbol"
    ).fetchall()
    series = load_price_series(connection, [stock["symbol"] for stock in stocks])

    metrics = []
    for stock in stocks:
        pairs = series.get(stock["symbol"], [])
        returns = daily_returns(pairs)
        volatility = annualized_volatility(returns)
        growth = annualized_return(pairs)

        if volatility is None or growth is None or volatility <= 0:
            continue

        ratio = growth / volatility
        sector_weight = sector_weights.get(stock["sector"], 0.0)
        penalty_applied = sector_weight >= SECTOR_OVERWEIGHT
        penalty = SECTOR_PENALTY if penalty_applied else 1.0

        metrics.append(
            {
                "symbol": stock["symbol"],
                "company_name": stock["company_name"],
                "sector": stock["sector"],
                "annualized_return_percent": round(growth * 100, 2),
                "volatility_percent": round(volatility * 100, 2),
                "risk_adjusted_ratio": round(ratio, 3),
                "sector_weight_percent": round(sector_weight, 2),
                "already_held": stock["symbol"] in held_symbols,
                "penalty_applied": penalty_applied,
                "penalty_multiplier": penalty,
                "score": round(ratio * penalty, 3),
            }
        )

    candidates = [
        item
        for item in metrics
        if volatility_cap is None or item["volatility_percent"] <= volatility_cap
    ]
    candidates.sort(key=lambda item: item["score"], reverse=True)

    return {
        "profile": profile,
        "volatility_cap": volatility_cap,
        "metrics": metrics,
        "candidates": candidates,
        "sector_weights": sector_weights,
    }


def _rationale(
    item: dict,
    profile: str,
    volatility_cap: float | None,
    sector_weight: float,
) -> str:
    parts = [
        f"2017 annualized return {item['annualized_return_percent']:.1f}%"
        f" with {item['volatility_percent']:.1f}% volatility"
        f" (ratio {item['risk_adjusted_ratio']:.2f})."
    ]

    if volatility_cap is not None:
        parts.append(f"Within the {profile} volatility cap of {volatility_cap:.0f}%.")

    if sector_weight >= SECTOR_OVERWEIGHT:
        parts.append(
            f"{item['sector']} is already {sector_weight:.1f}% of your portfolio,"
            " so the score was reduced by 25%."
        )

    if item["already_held"]:
        parts.append("You already hold this stock.")

    parts.append("Historical 2017 data, not a forecast.")
    return " ".join(parts)


def build_recommendations(connection, user: dict, limit: int = 5) -> dict:
    evaluation = _evaluate(connection, user)
    top = evaluation["candidates"][:limit]

    for item in top:
        item["rationale"] = _rationale(
            item,
            evaluation["profile"],
            evaluation["volatility_cap"],
            item["sector_weight_percent"],
        )

    return {
        "profile": evaluation["profile"],
        "volatility_cap": evaluation["volatility_cap"],
        "limit": limit,
        "count": len(top),
        "candidates_considered": len(evaluation["candidates"]),
        "recommendations": top,
    }


def explain(connection, user: dict, symbol: str) -> dict | None:
    normalized = (symbol or "").strip().upper()
    evaluation = _evaluate(connection, user)

    target = next(
        (item for item in evaluation["metrics"] if item["symbol"] == normalized),
        None,
    )
    if target is None:
        return None

    candidates = evaluation["candidates"]
    rank = next(
        (
            position + 1
            for position, item in enumerate(candidates)
            if item["symbol"] == normalized
        ),
        None,
    )
    eligible = rank is not None
    cap = evaluation["volatility_cap"]

    breakdown = [
        {
            "key": "return",
            "label": "Annualized return (2017)",
            "value": f"{target['annualized_return_percent']:.2f}%",
            "detail": "Close-to-close growth scaled to a 252-trading-day year.",
        },
        {
            "key": "volatility",
            "label": "Annualized volatility",
            "value": f"{target['volatility_percent']:.2f}%",
            "detail": "Standard deviation of daily returns multiplied by âˆš252.",
        },
        {
            "key": "ratio",
            "label": "Risk-adjusted ratio",
            "value": f"{target['risk_adjusted_ratio']:.2f}",
            "detail": "Annualized return divided by annualized volatility.",
        },
        {
            "key": "profile",
            "label": "Risk profile filter",
            "value": (
                "No volatility cap" if cap is None else f"Cap {cap:.0f}%"
            ),
            "detail": (
                f"Guided by the {evaluation['profile']} profile."
                + (
                    ""
                    if cap is None
                    else f" Stocks above {cap:.0f}% volatility are excluded."
                )
            ),
        },
        {
            "key": "sector",
            "label": "Sector concentration",
            "value": f"{target['sector']} {target['sector_weight_percent']:.1f}%",
            "detail": (
                "Sector is 50% or more of your portfolio, so the score was multiplied by 0.75."
                if target["penalty_applied"]
                else "Sector exposure is below the 50% penalty threshold."
            ),
        },
        {
            "key": "holding",
            "label": "Already held",
            "value": "Yes" if target["already_held"] else "No",
            "detail": (
                "Holding status is shown for context; it does not change the score."
            ),
        },
    ]

    rationale = _rationale(
        target,
        evaluation["profile"],
        cap,
        target["sector_weight_percent"],
    )
    if not eligible:
        rationale = (
            f"Excluded by the {evaluation['profile']} profile: volatility"
            f" {target['volatility_percent']:.1f}% exceeds the"
            f" {cap:.0f}% cap. {rationale}"
        )

    return {
        "symbol": target["symbol"],
        "company_name": target["company_name"],
        "sector": target["sector"],
        "profile": evaluation["profile"],
        "volatility_cap": cap,
        "eligible": eligible,
        "rank": rank,
        "total_candidates": len(candidates),
        "annualized_return_percent": target["annualized_return_percent"],
        "volatility_percent": target["volatility_percent"],
        "risk_adjusted_ratio": target["risk_adjusted_ratio"],
        "sector_weight_percent": target["sector_weight_percent"],
        "penalty_applied": target["penalty_applied"],
        "already_held": target["already_held"],
        "score": target["score"],
        "rationale": rationale,
        "breakdown": breakdown,
    }


def save_recommendations(
    connection, user_id: int, items: list[dict], created_at: str
) -> None:
    connection.execute("DELETE FROM recommendations WHERE user_id = ?", (user_id,))
    if not items:
        return

    connection.executemany(
        "INSERT INTO recommendations (user_id, symbol, score, rationale, created_at)"
        " VALUES (?, ?, ?, ?, ?)",
        [
            (user_id, item["symbol"], item["score"], item["rationale"], created_at)
            for item in items
        ],
    )
```

---

## `backend\services\risk_profile_service.py`

```python
QUESTIONS = [
    {
        "id": "horizon",
        "prompt": "How long do you plan to stay invested?",
        "options": [
            {"label": "Less than 1 year", "score": 0},
            {"label": "1 to 3 years", "score": 1},
            {"label": "5 years or more", "score": 2},
        ],
    },
    {
        "id": "drawdown",
        "prompt": "Your portfolio drops 20% in a month. What do you do?",
        "options": [
            {"label": "Sell to stop further losses", "score": 0},
            {"label": "Hold and wait for recovery", "score": 1},
            {"label": "Buy more at lower prices", "score": 2},
        ],
    },
    {
        "id": "experience",
        "prompt": "How much investing experience do you have?",
        "options": [
            {"label": "None yet", "score": 0},
            {"label": "Some â€” a few trades or funds", "score": 1},
            {"label": "Active investor for years", "score": 2},
        ],
    },
    {
        "id": "goal",
        "prompt": "What matters most for this portfolio?",
        "options": [
            {"label": "Protecting what I have", "score": 0},
            {"label": "Balanced growth with guardrails", "score": 1},
            {"label": "Maximising long-term growth", "score": 2},
        ],
    },
]


class RiskQuizError(ValueError):
    pass


def questionnaire() -> dict:
    return {
        "count": len(QUESTIONS),
        "max_score": sum(len(question["options"]) - 1 for question in QUESTIONS),
        "questions": QUESTIONS,
    }


def grade(answers: dict[str, int]) -> dict:
    question_ids = [question["id"] for question in QUESTIONS]
    if set(answers) != set(question_ids):
        raise RiskQuizError("Answer every question exactly once")

    total = 0
    detail = []
    for question in QUESTIONS:
        selected = answers[question["id"]]
        if not 0 <= int(selected) < len(question["options"]):
            raise RiskQuizError(
                f"Option out of range for question {question['id']}"
            )
        option = question["options"][int(selected)]
        total += option["score"]
        detail.append(
            {
                "question_id": question["id"],
                "selected": int(selected),
                "label": option["label"],
                "score": option["score"],
            }
        )

    max_score = sum(len(question["options"]) - 1 for question in QUESTIONS)
    if total <= 2:
        profile = "conservative"
    elif total <= 5:
        profile = "moderate"
    else:
        profile = "aggressive"

    return {
        "score": total,
        "max_score": max_score,
        "risk_profile": profile,
        "answers": detail,
    }
```

---

## `backend\services\risk_service.py`

```python
from math import sqrt

import numpy as np

from .market_math import (
    TRADING_DAYS,
    annualized_volatility,
    daily_returns,
    load_price_series,
)
from .portfolio_service import build_portfolio

LEVEL_ORDER = {"low": 0, "medium": 1, "high": 2}


def _level(value: float, medium: float, high: float) -> str:
    if value >= high:
        return "high"
    if value >= medium:
        return "medium"
    return "low"


def _highest(levels: list[str]) -> str:
    if not levels:
        return "none"
    return max(levels, key=lambda level: LEVEL_ORDER[level])


def analyze(connection, user_id: int) -> dict:
    portfolio = build_portfolio(connection, user_id)
    priced = [holding for holding in portfolio["holdings"] if holding["priced"]]

    result = {
        "as_of": portfolio["as_of"],
        "priced_count": len(priced),
        "unpriced_count": portfolio["unpriced_count"],
        "portfolio_volatility": None,
        "risk_level": "none",
        "hhi": 0.0,
        "effective_positions": 0.0,
        "max_position_percent": 0.0,
        "max_position_symbol": None,
        "sector_weights": [],
        "holdings": [],
        "alerts": [],
    }

    if not priced:
        return result

    symbols = [holding["symbol"] for holding in priced]
    series = load_price_series(connection, symbols)
    returns = {symbol: daily_returns(series.get(symbol, [])) for symbol in symbols}
    weights = np.array(
        [holding["allocation_percent"] / 100 for holding in priced], dtype=float
    )

    for holding in priced:
        stock_returns = returns[holding["symbol"]]
        volatility = annualized_volatility(stock_returns)
        result["holdings"].append(
            {
                "symbol": holding["symbol"],
                "weight_percent": holding["allocation_percent"],
                "volatility_percent": (
                    round(volatility * 100, 2) if volatility is not None else None
                ),
                "observations": len(stock_returns),
            }
        )

    aligned_dates = sorted(set.intersection(*(set(r) for r in returns.values())))
    if len(aligned_dates) >= 2:
        matrix = np.array(
            [[returns[symbol][date] for symbol in symbols] for date in aligned_dates],
            dtype=float,
        )
        if len(symbols) == 1:
            variance = float(np.var(matrix[:, 0], ddof=1))
        else:
            covariance = np.cov(matrix, rowvar=False, ddof=1)
            variance = float(weights @ covariance @ weights)

        if variance > 0:
            result["portfolio_volatility"] = round(
                sqrt(variance) * sqrt(TRADING_DAYS) * 100, 2
            )

    hhi = float(np.sum(weights**2))
    effective_positions = 1.0 / hhi if hhi > 0 else 0.0
    max_position = max(priced, key=lambda holding: holding["allocation_percent"])

    sector_totals: dict[str, float] = {}
    for holding in priced:
        sector = holding["sector"]
        sector_totals[sector] = (
            sector_totals.get(sector, 0.0) + holding["allocation_percent"]
        )
    sector_weights = [
        {"sector": sector, "weight_percent": round(weight, 2)}
        for sector, weight in sorted(sector_totals.items(), key=lambda kv: -kv[1])
    ]

    result.update(
        {
            "hhi": round(hhi, 4),
            "effective_positions": round(effective_positions, 2),
            "max_position_percent": round(max_position["allocation_percent"], 2),
            "max_position_symbol": max_position["symbol"],
            "sector_weights": sector_weights,
        }
    )

    levels = []
    alerts = []

    volatility = result["portfolio_volatility"]
    if volatility is not None:
        band = _level(volatility, 20, 35)
        levels.append(band)
        if band != "low":
            alerts.append(
                {
                    "alert_type": "volatility",
                    "severity": band,
                    "message": (
                        f"Portfolio volatility is {volatility:.1f}% annualized"
                        f" ({band} risk)."
                    ),
                }
            )

    band = _level(hhi, 0.15, 0.25)
    levels.append(band)
    if band != "low":
        alerts.append(
            {
                "alert_type": "concentration",
                "severity": band,
                "message": (
                    f"Portfolio HHI is {hhi:.2f}"
                    f" (~{effective_positions:.1f} effective positions)."
                ),
            }
        )

    band = _level(max_position["allocation_percent"], 25, 40)
    levels.append(band)
    if band != "low":
        alerts.append(
            {
                "alert_type": "position_size",
                "severity": band,
                "message": (
                    f"{max_position['symbol']} is"
                    f" {max_position['allocation_percent']:.1f}% of the portfolio."
                ),
            }
        )

    largest_sector = sector_weights[0]
    band = _level(largest_sector["weight_percent"], 35, 50)
    levels.append(band)
    if band != "low":
        alerts.append(
            {
                "alert_type": "sector_concentration",
                "severity": band,
                "message": (
                    f"{largest_sector['sector']} sector is"
                    f" {largest_sector['weight_percent']:.1f}% of the portfolio."
                ),
            }
        )

    result["alerts"] = alerts
    result["risk_level"] = _highest(levels)
    return result


def save_alerts(connection, user_id: int, alerts: list[dict], created_at: str) -> None:
    connection.execute("DELETE FROM risk_alerts WHERE user_id = ?", (user_id,))
    if not alerts:
        return

    connection.executemany(
        "INSERT INTO risk_alerts"
        " (user_id, alert_type, severity, message, created_at)"
        " VALUES (?, ?, ?, ?, ?)",
        [
            (
                user_id,
                alert["alert_type"],
                alert["severity"],
                alert["message"],
                created_at,
            )
            for alert in alerts
        ],
    )
```

---

## `backend\services\simulator_service.py`

```python
from math import sqrt

import numpy as np

from .market_math import (
    TRADING_DAYS,
    annualized_return,
    annualized_volatility,
    daily_returns,
    load_price_series,
)
from .portfolio_service import build_portfolio
from .risk_service import analyze as analyze_risk
from .stock_service import get_stock


def simulate(connection, user_id: int, allocations: dict[str, float]) -> dict:
    symbols = list(allocations)
    unknown = [symbol for symbol in symbols if get_stock(symbol) is None]
    if unknown:
        raise ValueError(f"Unknown stock symbols: {', '.join(sorted(unknown))}")

    series = load_price_series(connection, symbols)
    returns = {symbol: daily_returns(series.get(symbol, [])) for symbol in symbols}

    missing = [
        symbol
        for symbol in symbols
        if len(returns[symbol]) < 2 or not series.get(symbol)
    ]
    if missing:
        raise ValueError(
            f"Not enough price history for: {', '.join(sorted(missing))}"
        )

    total = sum(allocations.values())
    if total <= 0:
        raise ValueError("Total allocation must be greater than zero")

    weights = np.array(
        [allocations[symbol] / total for symbol in symbols], dtype=float
    )

    holdings = []
    sector_totals: dict[str, float] = {}
    weighted_return = 0.0
    for symbol in symbols:
        stock = get_stock(symbol)
        pairs = series[symbol]
        growth = annualized_return(pairs)
        volatility = annualized_volatility(returns[symbol])
        weight = allocations[symbol] / total
        weighted_return += (growth or 0.0) * weight
        sector = stock["sector"]
        sector_totals[sector] = sector_totals.get(sector, 0.0) + weight * 100

        holdings.append(
            {
                "symbol": symbol,
                "company_name": stock["company_name"],
                "sector": sector,
                "amount": round(allocations[symbol], 2),
                "weight_percent": round(weight * 100, 2),
                "annualized_return_percent": (
                    round(growth * 100, 2) if growth is not None else None
                ),
                "volatility_percent": (
                    round(volatility * 100, 2)
                    if volatility is not None
                    else None
                ),
            }
        )

    aligned_dates = sorted(set.intersection(*(set(r) for r in returns.values())))
    portfolio_volatility = None
    if len(aligned_dates) >= 2:
        matrix = np.array(
            [[returns[symbol][date] for symbol in symbols] for date in aligned_dates],
            dtype=float,
        )
        if len(symbols) == 1:
            variance = float(np.var(matrix[:, 0], ddof=1))
        else:
            covariance = np.cov(matrix, rowvar=False, ddof=1)
            variance = float(weights @ covariance @ weights)
        if variance > 0:
            portfolio_volatility = round(
                sqrt(variance) * sqrt(TRADING_DAYS) * 100, 2
            )

    hhi = float(np.sum(weights**2))
    effective = 1.0 / hhi if hhi > 0 else 0.0

    sector_weights = [
        {"sector": sector, "weight_percent": round(weight, 2)}
        for sector, weight in sorted(sector_totals.items(), key=lambda kv: -kv[1])
    ]

    warnings = []
    largest = max(holdings, key=lambda item: item["weight_percent"])
    if largest["weight_percent"] > 40:
        warnings.append(
            f"{largest['symbol']} would be {largest['weight_percent']:.0f}% of"
            " the simulated portfolio (above the 40% position guideline)."
        )
    if sector_weights and sector_weights[0]["weight_percent"] > 50:
        warnings.append(
            f"{sector_weights[0]['sector']} would be"
            f" {sector_weights[0]['weight_percent']:.0f}% of the simulated"
            " portfolio (above the 50% sector guideline)."
        )
    if portfolio_volatility is not None and portfolio_volatility > 35:
        warnings.append(
            f"Simulated volatility is {portfolio_volatility:.1f}%, which is high"
            " for most investors."
        )

    portfolio = build_portfolio(connection, user_id)
    risk = analyze_risk(connection, user_id)
    current_volatility = risk["portfolio_volatility"]

    return {
        "invested_total": round(total, 2),
        "holdings": holdings,
        "portfolio_volatility": portfolio_volatility,
        "expected_annual_return_percent": round(weighted_return * 100, 2),
        "hhi": round(hhi, 4),
        "effective_positions": round(effective, 2),
        "sector_weights": sector_weights,
        "warnings": warnings,
        "current": {
            "value": portfolio["total_value"],
            "holdings_count": portfolio["count"],
            "portfolio_volatility": current_volatility,
            "hhi": risk["hhi"],
            "effective_positions": risk["effective_positions"],
        },
        "changes": {
            "volatility": (
                round(portfolio_volatility - current_volatility, 2)
                if portfolio_volatility is not None
                and current_volatility is not None
                else None
            ),
            "hhi": round(hhi - risk["hhi"], 4),
        },
        "note": (
            "Simulation uses historical 2017 returns and assumes the allocation"
            " is held with no rebalancing. Nothing is saved."
        ),
    }
```

---

## `backend\services\stock_service.py`

```python
from .. import database
from .tokenization import tokenize

_rows: list[dict] = []
_index: dict[str, dict] = {}


def refresh() -> None:
    global _rows, _index

    try:
        with database.get_conn() as connection:
            rows = connection.execute(
                "SELECT symbol, company_name, sector FROM stocks ORDER BY symbol"
            ).fetchall()
    except Exception:
        rows = []

    _rows = [dict(row) for row in rows]
    _index = {row["symbol"].upper(): row for row in _rows}


def all_stocks() -> list[dict]:
    return [dict(row) for row in _rows]


def get_stock(symbol: str) -> dict | None:
    row = _index.get((symbol or "").strip().upper())
    return dict(row) if row else None


def search_stocks(query: str, limit: int = 10) -> list[dict]:
    normalized = (query or "").strip().upper()
    if not normalized:
        return []

    exact = _index.get(normalized)
    if exact is not None:
        return [{**dict(exact), "match": "exact"}]

    query_tokens = tokenize(query)
    if not query_tokens:
        return []

    results = []
    for row in _rows:
        target_tokens = tokenize(row["symbol"]) + tokenize(row["company_name"])
        if all(
            any(query_token in target for target in target_tokens)
            for query_token in query_tokens
        ):
            results.append({**dict(row), "match": "partial"})
            if len(results) >= limit:
                break

    return results
```

---

## `backend\services\tokenization.py`

```python
import re

TOKEN_PATTERN = re.compile(r"[a-z0-9]+")


def tokenize(text: str | None) -> list[str]:
    if not text:
        return []
    return TOKEN_PATTERN.findall(text.lower())
```

---

## `backend\services\watchlist_service.py`

```python
def _latest_price(connection, symbol: str):
    return connection.execute(
        "SELECT date, close FROM price_history"
        " WHERE symbol = ? ORDER BY date DESC LIMIT 1",
        (symbol,),
    ).fetchone()


def add(connection, user_id: int, symbol: str, created_at: str) -> dict:
    latest = _latest_price(connection, symbol)
    cursor = connection.execute(
        "INSERT OR IGNORE INTO watchlist"
        " (user_id, symbol, first_price, first_price_date, added_at)"
        " VALUES (?, ?, ?, ?, ?)",
        (
            user_id,
            symbol,
            latest["close"] if latest else None,
            latest["date"] if latest else None,
            created_at,
        ),
    )
    return {"symbol": symbol, "added": cursor.rowcount > 0}


def list_items(connection, user_id: int) -> list[dict]:
    rows = connection.execute(
        "SELECT w.symbol, w.first_price, w.first_price_date, w.added_at,"
        " s.company_name, s.sector, p.close AS latest_close,"
        " p.date AS latest_date"
        " FROM watchlist w"
        " JOIN stocks s ON s.symbol = w.symbol"
        " LEFT JOIN price_history p ON p.symbol = w.symbol"
        "  AND p.date = (SELECT MAX(date) FROM price_history"
        "               WHERE symbol = w.symbol)"
        " WHERE w.user_id = ? ORDER BY w.id",
        (user_id,),
    ).fetchall()

    items = []
    for row in rows:
        change = None
        change_percent = None
        if (
            row["latest_close"] is not None
            and row["first_price"] is not None
            and row["first_price"] > 0
        ):
            change = round(row["latest_close"] - row["first_price"], 2)
            change_percent = round(change / row["first_price"] * 100, 2)

        items.append(
            {
                "symbol": row["symbol"],
                "company_name": row["company_name"],
                "sector": row["sector"],
                "first_price": row["first_price"],
                "first_price_date": row["first_price_date"],
                "latest_close": (
                    round(row["latest_close"], 2)
                    if row["latest_close"] is not None
                    else None
                ),
                "latest_date": row["latest_date"],
                "change": change,
                "change_percent": change_percent,
                "added_at": row["added_at"],
                "priced": row["latest_close"] is not None,
            }
        )
    return items


def remove(connection, user_id: int, symbol: str) -> bool:
    cursor = connection.execute(
        "DELETE FROM watchlist WHERE user_id = ? AND symbol = ?",
        (user_id, symbol),
    )
    return cursor.rowcount > 0
```

---

## `backend\utils\__init__.py`

```python

```

---

## `backend\utils\importer.py`

```python
import csv
from datetime import datetime
from pathlib import Path

from .. import config, database

REQUIRED_COLUMNS = {"Date", "Open", "High", "Low", "Close", "Volume", "Name"}
PRICE_COLUMNS = ("Open", "High", "Low", "Close", "Volume")


def load_symbols(path: Path | None = None) -> list[tuple[str, str, str]]:
    file_path = Path(path) if path else config.DATASET_DIR / "symbols.csv"

    with open(file_path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        fields = set(reader.fieldnames or [])
        if not {"symbol", "company_name", "sector"}.issubset(fields):
            raise ValueError(
                "symbols.csv must contain symbol, company_name and sector columns"
            )

        symbols = []
        for row in reader:
            symbol = (row.get("symbol") or "").strip().upper()
            company = (row.get("company_name") or "").strip()
            sector = (row.get("sector") or "").strip()
            if symbol and company and sector:
                symbols.append((symbol, company, sector))

    if not symbols:
        raise ValueError("symbols.csv has no valid rows")

    return symbols


def read_prices(price_path: Path, known_symbols: set[str]):
    summary = {
        "processed": 0,
        "skipped_blank": 0,
        "skipped_invalid": 0,
        "skipped_unknown": 0,
        "duplicates": 0,
    }
    seen = set()
    batch = []

    with open(price_path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        fields = set(reader.fieldnames or [])
        if not REQUIRED_COLUMNS.issubset(fields):
            raise ValueError(
                "Price dataset must contain Date, Open, High, Low, Close,"
                " Volume and Name columns"
            )

        for row in reader:
            symbol = (row.get("Name") or "").strip().upper()
            if symbol not in known_symbols:
                summary["skipped_unknown"] += 1
                continue

            raw_values = [row.get(column) for column in ("Date",) + PRICE_COLUMNS]
            if any(value is None or str(value).strip() == "" for value in raw_values):
                summary["skipped_blank"] += 1
                continue

            try:
                date_value = (
                    datetime.strptime(row["Date"].strip(), "%Y-%m-%d")
                    .date()
                    .isoformat()
                )
                open_price, high, low, close, volume = (
                    float(row[column]) for column in PRICE_COLUMNS
                )
            except (TypeError, ValueError):
                summary["skipped_invalid"] += 1
                continue

            if (
                min(open_price, high, low, close) <= 0
                or volume < 0
                or high < low
            ):
                summary["skipped_invalid"] += 1
                continue

            key = (symbol, date_value)
            if key in seen:
                summary["duplicates"] += 1
                continue

            seen.add(key)
            batch.append((symbol, date_value, open_price, high, low, close, volume))

    summary["processed"] = len(batch)
    return summary, batch


def run_import(price_path: Path | None = None) -> dict:
    price_file = Path(price_path) if price_path else config.DATASET_DIR / "stocks.csv"
    symbols = load_symbols()
    known_symbols = {symbol for symbol, _, _ in symbols}
    summary, batch = read_prices(price_file, known_symbols)

    with database.get_conn() as connection:
        connection.executemany(
            "INSERT INTO stocks (symbol, company_name, sector) VALUES (?, ?, ?)"
            " ON CONFLICT(symbol) DO UPDATE SET"
            " company_name = excluded.company_name, sector = excluded.sector",
            symbols,
        )
        connection.executemany(
            "INSERT INTO price_history"
            " (symbol, date, open, high, low, close, volume)"
            " VALUES (?, ?, ?, ?, ?, ?, ?)"
            " ON CONFLICT(symbol, date) DO UPDATE SET"
            " open = excluded.open, high = excluded.high, low = excluded.low,"
            " close = excluded.close, volume = excluded.volume",
            batch,
        )

    summary["stocks"] = len(symbols)
    return summary


def main() -> None:
    database.init_db()
    summary = run_import()
    print("Dataset import complete")
    for key, value in summary.items():
        print(f"  {key}: {value}")


if __name__ == "__main__":
    main()
```

---

## `cli.py`

```python
"""InvestIQ â€” interactive Python command-line application.

A complete terminal interface for the portfolio system. It talks directly to
the same Python services the web API uses, so no server or browser is needed.

    python cli.py

Everything you can do on the website is available here: register and sign in,
manage holdings, analyse risk, read recommendations, run the what-if simulator,
compare stocks, keep a watchlist and journal, take the lessons and quizzes, and
set your risk profile.
"""
from __future__ import annotations

import os
import re
import sys
from datetime import date, datetime

from backend import auth, database
from backend.services import (
    comparison_service,
    insights_service,
    journal_service,
    learning_service,
    portfolio_service,
    recommendation_service,
    risk_profile_service,
    risk_service,
    simulator_service,
    stock_service,
    watchlist_service,
)
from backend.utils import importer

ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")


def enable_ansi() -> bool:
    if os.name != "nt":
        return True
    try:
        import ctypes

        kernel32 = ctypes.windll.kernel32
        handle = kernel32.GetStdHandle(-11)
        mode = ctypes.c_uint32()
        if not kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
            return False
        return bool(kernel32.SetConsoleMode(handle, mode.value | 0x0004))
    except Exception:
        return False


def configure_output() -> None:
    """Make stdout/stderr UTF-8 so box-drawing and glyphs render on Windows."""
    if os.name == "nt":
        try:
            import ctypes

            ctypes.windll.kernel32.SetConsoleOutputCP(65001)
        except Exception:
            pass
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


class Style:
    def __init__(self, enabled: bool):
        self.enabled = enabled

    def _wrap(self, code: str, text: str) -> str:
        if not self.enabled:
            return text
        return f"\x1b[{code}m{text}\x1b[0m"

    def bold(self, text: str) -> str:
        return self._wrap("1", text)

    def dim(self, text: str) -> str:
        return self._wrap("2", text)

    def lime(self, text: str) -> str:
        return self._wrap("38;5;191", text)

    def green(self, text: str) -> str:
        return self._wrap("38;5;114", text)

    def red(self, text: str) -> str:
        return self._wrap("38;5;210", text)

    def amber(self, text: str) -> str:
        return self._wrap("38;5;222", text)

    def steel(self, text: str) -> str:
        return self._wrap("38;5;250", text)


S = Style(False)


def vlen(text: str) -> int:
    return len(ANSI_RE.sub("", str(text)))


def pad(text: str, width: int, align: str) -> str:
    text = str(text)
    gap = max(width - vlen(text), 0)
    return text + " " * gap if align == "l" else " " * gap + text


def render_table(headers: list[str], rows: list[list], aligns: list[str] | None = None) -> str:
    if not rows:
        return ""
    aligns = aligns or ["l"] * len(headers)
    widths = [vlen(header) for header in headers]
    for row in rows:
        for index, cell in enumerate(row):
            widths[index] = max(widths[index], vlen(cell))

    lines = [
        "  ".join(pad(header, widths[i], "l") for i, header in enumerate(headers)),
        "  ".join("-" * width for width in widths),
    ]
    for row in rows:
        lines.append(
            "  ".join(pad(cell, widths[i], aligns[i]) for i, cell in enumerate(row))
        )
    return "\n".join(lines)


def money(value) -> str:
    if value is None or value == "":
        return "â€”"
    try:
        return f"${float(value):,.2f}"
    except (TypeError, ValueError):
        return "â€”"


def pct(value, digits: int = 2) -> str:
    if value is None or value == "":
        return "â€”"
    try:
        return f"{float(value):.{digits}f}%"
    except (TypeError, ValueError):
        return "â€”"


def signed(value, digits: int = 2) -> str:
    if value is None or value == "":
        return "â€”"
    try:
        number = float(value)
    except (TypeError, ValueError):
        return "â€”"
    sign = "+" if number > 0 else ""
    return f"{sign}{number:.{digits}f}"


def qty(value) -> str:
    if value is None:
        return "â€”"
    return f"{float(value):,.4f}".rstrip("0").rstrip(".")


def tone(value, text: str) -> str:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return text
    if number > 0:
        return S.green(text)
    if number < 0:
        return S.red(text)
    return text


def heading(title: str) -> None:
    print()
    print(S.bold(S.lime(title)))
    print(S.dim("â”€" * min(len(title) + 4, 72)))


def error(message: str) -> None:
    print(S.red(f"  ! {message}"))


def success(message: str) -> None:
    print(S.green(f"  + {message}"))


def note(message: str) -> None:
    print(S.dim(f"  {message}"))


def banner() -> None:
    print()
    print(S.bold("  InvestIQ") + S.dim("  Â·  Python portfolio terminal"))
    note("Historical 2017 dataset. Educational analysis, not investment advice.")


def ask(prompt: str, default: str | None = None) -> str:
    suffix = f" [{default}]" if default is not None else ""
    while True:
        try:
            raw = input(S.steel(f"  {prompt}{suffix}: ")).strip()
        except (EOFError, KeyboardInterrupt):
            print()
            raise SystemExit(0)
        if raw:
            return raw
        if default is not None:
            return default
        error("Please enter a value.")


def ask_float(prompt: str, default: float | None = None, minimum: float | None = None) -> float:
    while True:
        raw = ask(prompt, None if default is None else str(default))
        try:
            value = float(raw)
        except ValueError:
            error("Enter a number.")
            continue
        if minimum is not None and value <= minimum:
            error(f"Must be greater than {minimum}.")
            continue
        return value


def ask_int(prompt: str, default: int | None = None, minimum: int | None = None) -> int:
    while True:
        raw = ask(prompt, None if default is None else str(default))
        try:
            value = int(raw)
        except ValueError:
            error("Enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            error(f"Must be at least {minimum}.")
            continue
        return value


def ask_yes_no(prompt: str, default: bool = False) -> bool:
    default_label = "Y/n" if default else "y/N"
    while True:
        try:
            raw = input(S.steel(f"  {prompt} ({default_label}): ")).strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            raise SystemExit(0)
        if not raw:
            return default
        if raw.startswith("y"):
            return True
        if raw.startswith("n"):
            return False
        error("Answer yes or no.")


def choose(options: list[tuple[str, str]]) -> str:
    valid = {key for key, _ in options}
    for key, label in options:
        print(f"  {S.lime(key.rjust(2))}  {label}")
    while True:
        raw = ask("Select").strip()
        if raw in valid:
            return raw
        error("Not an option.")


def pause() -> None:
    try:
        input(S.dim("\n  Press Enter to continue..."))
    except (EOFError, KeyboardInterrupt):
        print()
        raise SystemExit(0)


def bootstrap() -> None:
    database.init_db()
    with database.get_conn() as connection:
        count = connection.execute("SELECT COUNT(*) AS c FROM stocks").fetchone()["c"]
    if count == 0:
        print(S.dim("  Importing dataset (first run)..."))
        importer.run_import()
    stock_service.refresh()


class App:
    def __init__(self) -> None:
        self.user: dict | None = None

    def user_dict(self) -> dict:
        return {
            "id": self.user["id"],
            "risk_profile": self.user["risk_profile"],
            "experience_level": self.user["experience_level"],
        }

    def reload_user(self) -> None:
        with database.get_conn() as connection:
            row = connection.execute(
                "SELECT * FROM users WHERE id = ?", (self.user["id"],)
            ).fetchone()
        self.user = dict(row)

    def run(self) -> None:
        while True:
            if self.user is None:
                if not self.landing():
                    break
            else:
                if not self.workspace():
                    break
        print(S.dim("\n  Goodbye."))

    def landing(self) -> bool:
        banner()
        print()
        choice = choose(
            [
                ("1", "Sign in"),
                ("2", "Create an account"),
                ("0", "Exit"),
            ]
        )
        if choice == "1":
            self.login()
        elif choice == "2":
            self.register()
        else:
            return False
        return True

    def register(self) -> None:
        heading("Create your investor profile")
        name = ask("Full name")
        email = ask("Email").lower()
        while True:
            password = ask("Password (min 8 characters)")
            if len(password) < 8:
                error("Password must be at least 8 characters.")
                continue
            break
        family_income = ask_float("Annual family income", default=500000.0, minimum=0)
        account_balance = ask_float("Account balance", default=100000.0, minimum=0)
        used = ask_yes_no("Have you used an investing platform before?", default=False)

        with database.get_conn() as connection:
            existing = connection.execute(
                "SELECT id FROM users WHERE email = ?", (email,)
            ).fetchone()
            if existing is not None:
                error("That email is already registered. Try signing in.")
                pause()
                return
            cursor = connection.execute(
                "INSERT INTO users"
                " (name, email, password_hash, family_income, account_balance,"
                "  used_platform, created_at)"
                " VALUES (?, ?, ?, ?, ?, ?, ?)",
                (
                    name.strip(),
                    email,
                    auth.hash_password(password),
                    family_income,
                    account_balance,
                    int(used),
                    auth.utc_now_iso(),
                ),
            )
            user_id = cursor.lastrowid
            row = connection.execute(
                "SELECT * FROM users WHERE id = ?", (user_id,)
            ).fetchone()

        self.user = dict(row)
        success(f"Welcome, {self.user['name']}.")
        self.set_experience(initial=True)
        pause()

    def login(self) -> None:
        heading("Sign in")
        email = ask("Email").lower()
        password = ask("Password")
        with database.get_conn() as connection:
            row = connection.execute(
                "SELECT * FROM users WHERE email = ?", (email,)
            ).fetchone()
        if row is None or not auth.verify_password(password, row["password_hash"]):
            error("Invalid email or password.")
            pause()
            return
        self.user = dict(row)
        success(f"Signed in as {self.user['name']}.")
        pause()

    def set_experience(self, initial: bool = False) -> None:
        heading("Experience level")
        note("This shapes how much risk we surface and how deep the analytics go.")
        options = [
            ("1", "Beginner â€” guided, lower-risk ideas"),
            ("2", "Intermediate â€” balanced mix"),
            ("3", "Advanced â€” detailed analytics"),
        ]
        choice = choose(options)
        level = {"1": "beginner", "2": "intermediate", "3": "advanced"}[choice]
        with database.get_conn() as connection:
            connection.execute(
                "UPDATE users SET experience_level = ? WHERE id = ?",
                (level, self.user["id"]),
            )
        self.reload_user()
        success(f"Experience level set to {level}.")
        if not initial:
            pause()

    def portfolio_summary(self) -> dict:
        with database.get_conn() as connection:
            return portfolio_service.build_portfolio(connection, self.user["id"])

    def risk_summary(self) -> dict:
        with database.get_conn() as connection:
            analysis = risk_service.analyze(connection, self.user["id"])
            risk_service.save_alerts(
                connection, self.user["id"], analysis["alerts"], auth.utc_now_iso()
            )
        return analysis

    def workspace(self) -> bool:
        portfolio = self.portfolio_summary()
        risk = self.risk_summary()

        print()
        print(
            S.bold(f"  {self.user['name']}")
            + S.dim(
                f"  Â·  profile {(self.user['risk_profile'] or 'not set')}"
                f"  Â·  value {money(portfolio['total_value'])}"
                f"  Â·  risk {risk['risk_level']}"
            )
        )
        print(S.dim("â”€" * 72))

        choice = choose(
            [
                ("1", "Portfolio overview"),
                ("2", "Add a holding"),
                ("3", "Remove a holding"),
                ("4", "Risk analysis"),
                ("5", "Recommendations"),
                ("6", "Explain a recommendation"),
                ("7", "Portfolio health score"),
                ("8", "What-if simulator"),
                ("9", "Compare stocks"),
                ("10", "Watchlist"),
                ("11", "Investment journal"),
                ("12", "Learning centre"),
                ("13", "Risk profile questionnaire"),
                ("14", "Account settings"),
                ("15", "Data quality report"),
                ("0", "Sign out"),
            ]
        )

        actions = {
            "1": self.show_portfolio,
            "2": self.add_holding,
            "3": self.remove_holding,
            "4": self.show_risk,
            "5": self.show_recommendations,
            "6": self.explain_recommendation,
            "7": self.show_health,
            "8": self.simulator,
            "9": self.compare,
            "10": self.watchlist,
            "11": self.journal,
            "12": self.learning,
            "13": self.risk_quiz,
            "14": self.account_settings,
            "15": self.data_quality,
        }

        if choice == "0":
            self.user = None
            print(S.dim("  Signed out."))
            return True

        actions[choice]()
        return True

    def show_portfolio(self) -> None:
        portfolio = self.portfolio_summary()
        heading("Portfolio overview")
        if portfolio["count"] == 0:
            note("No holdings yet. Use option 2 to add one.")
            pause()
            return

        print(
            f"  Value {S.bold(money(portfolio['total_value']))}"
            f"   Cost {money(portfolio['total_cost'])}"
            f"   P/L {tone(portfolio['total_pl'], money(portfolio['total_pl']))}"
            f" ({tone(portfolio['total_pl_percent'], signed(portfolio['total_pl_percent']) + '%')})"
            f"   as of {portfolio['as_of']}"
        )
        if portfolio["unpriced_count"]:
            note(f"{portfolio['unpriced_count']} holding(s) have no price in the dataset.")

        rows = []
        for holding in portfolio["holdings"]:
            rows.append(
                [
                    holding["symbol"],
                    qty(holding["quantity"]),
                    money(holding["purchase_price"]),
                    money(holding["latest_close"]) if holding["priced"] else "â€”",
                    money(holding["market_value"]) if holding["priced"] else "â€”",
                    tone(holding["unrealized_pl"], money(holding["unrealized_pl"]))
                    if holding["priced"]
                    else "â€”",
                    tone(holding["return_percent"], signed(holding["return_percent"]) + "%")
                    if holding["priced"]
                    else "â€”",
                    pct(holding["allocation_percent"], 1),
                ]
            )
        print()
        print(
            render_table(
                ["Symbol", "Qty", "Avg cost", "Last", "Value", "P/L", "Return", "Weight"],
                rows,
                ["l", "r", "r", "r", "r", "r", "r", "r"],
            )
        )
        pause()

    def add_holding(self) -> None:
        heading("Add a holding")
        symbol = ask("Symbol (e.g. AAPL)").strip().upper()
        stock = stock_service.get_stock(symbol)
        if stock is None:
            error(f"{symbol} is not in the dataset. Use option 9 to browse symbols.")
            pause()
            return

        print(S.dim(f"  {stock['company_name']} Â· {stock['sector']}"))
        quantity = ask_float("Quantity", minimum=0)
        price = ask_float("Buy price (USD)", minimum=0)
        while True:
            raw = ask("Purchase date (YYYY-MM-DD)", default="2017-06-01")
            try:
                purchase_date = datetime.strptime(raw, "%Y-%m-%d").date()
            except ValueError:
                error("Use the format YYYY-MM-DD.")
                continue
            if purchase_date > date.today():
                error("Purchase date cannot be in the future.")
                continue
            break
        note_text = ask("Journal note (optional)", default="")

        with database.get_conn() as connection:
            created_at = auth.utc_now_iso()
            portfolio_service.add_holding(
                connection,
                self.user["id"],
                stock["symbol"],
                quantity,
                price,
                purchase_date.isoformat(),
                created_at,
            )
            journal_service.log(
                connection,
                self.user["id"],
                "buy",
                stock["symbol"],
                quantity,
                price,
                note_text or None,
                created_at,
            )
            portfolio = portfolio_service.build_portfolio(connection, self.user["id"])

        success(
            f"Added {qty(quantity)} {stock['symbol']} @ {money(price)}."
            f" Portfolio value now {money(portfolio['total_value'])}."
        )
        pause()

    def remove_holding(self) -> None:
        heading("Remove a holding")
        portfolio = self.portfolio_summary()
        if portfolio["count"] == 0:
            note("You have no holdings to remove.")
            pause()
            return

        symbol = ask("Symbol to remove").strip().upper()
        with database.get_conn() as connection:
            existing = connection.execute(
                "SELECT quantity, purchase_price FROM holdings"
                " WHERE user_id = ? AND symbol = ?",
                (self.user["id"], symbol),
            ).fetchone()
            if existing is None:
                error(f"You do not hold {symbol}.")
                pause()
                return
            if not ask_yes_no(
                f"Remove all {qty(existing['quantity'])} {symbol}?", default=False
            ):
                note("Cancelled.")
                pause()
                return
            created_at = auth.utc_now_iso()
            connection.execute(
                "DELETE FROM holdings WHERE user_id = ? AND symbol = ?",
                (self.user["id"], symbol),
            )
            journal_service.log(
                connection,
                self.user["id"],
                "remove",
                symbol,
                existing["quantity"],
                existing["purchase_price"],
                None,
                created_at,
            )
        success(f"Removed {symbol}.")
        pause()

    def show_risk(self) -> None:
        risk = self.risk_summary()
        heading("Risk analysis")
        if risk["priced_count"] == 0:
            note("Add priced holdings to see volatility, concentration and alerts.")
            pause()
            return

        print(
            f"  Volatility {S.bold(pct(risk['portfolio_volatility'], 1))}"
            f"   HHI {risk['hhi']:.2f}"
            f"   Effective positions {risk['effective_positions']:.1f}"
            f"   Level {risk['risk_level']}"
        )

        if risk["sector_weights"]:
            print()
            print(S.dim("  Sector weights"))
            for sector in risk["sector_weights"]:
                bar = "â–ˆ" * int(round(sector["weight_percent"] / 3))
                print(f"    {sector['sector']:<22} {pct(sector['weight_percent'], 1):>7}  {S.lime(bar)}")

        if risk["alerts"]:
            print()
            print(S.dim("  Alerts"))
            for alert in risk["alerts"]:
                colour = S.red if alert["severity"] == "high" else S.amber
                print(f"    {colour('[' + alert['severity'].upper() + ']')} {alert['message']}")
        else:
            note("No risk alerts. Nicely balanced.")
        pause()

    def show_recommendations(self) -> None:
        heading("Smart recommendations")
        with database.get_conn() as connection:
            result = recommendation_service.build_recommendations(
                connection, self.user_dict(), limit=5
            )
            recommendation_service.save_recommendations(
                connection, self.user["id"], result["recommendations"], auth.utc_now_iso()
            )

        cap = result["volatility_cap"]
        cap_label = "no cap" if cap is None else f"cap {cap:.0f}%"
        note(
            f"Profile {result['profile']} ({cap_label})"
            f" Â· {result['candidates_considered']} eligible of {len(result['recommendations'])} shown"
        )
        if not result["recommendations"]:
            note("No picks match your volatility cap. Try a different risk profile.")
            pause()
            return

        rows = []
        for item in result["recommendations"]:
            rows.append(
                [
                    item["symbol"],
                    item["sector"],
                    pct(item["annualized_return_percent"], 1),
                    pct(item["volatility_percent"], 1),
                    f"{item['risk_adjusted_ratio']:.2f}",
                    f"{item['score']:.2f}",
                    "yes" if item["already_held"] else "",
                    "penalty" if item["penalty_applied"] else "",
                ]
            )
        print()
        print(
            render_table(
                ["Symbol", "Sector", "Return", "Vol", "Ratio", "Score", "Held", ""],
                rows,
                ["l", "l", "r", "r", "r", "r", "l", "l"],
            )
        )
        for item in result["recommendations"]:
            print(f"\n  {S.bold(item['symbol'])}: {S.dim(item['rationale'])}")
        pause()

    def explain_recommendation(self) -> None:
        heading("Explain a recommendation")
        symbol = ask("Symbol to explain (e.g. AAPL)").strip().upper()
        with database.get_conn() as connection:
            explanation = recommendation_service.explain(
                connection, self.user_dict(), symbol
            )
        if explanation is None:
            error(f"{symbol} is not in the dataset.")
            pause()
            return

        status = "eligible" if explanation["eligible"] else "excluded by volatility cap"
        rank = (
            f"rank {explanation['rank']} of {explanation['total_candidates']}"
            if explanation["rank"]
            else "not ranked"
        )
        score_text = S.lime(f"{explanation['score']:.2f}")
        print()
        print(
            f"  {S.bold(explanation['symbol'])} Â· {explanation['company_name']}"
            f" Â· score {score_text} Â· {status} Â· {rank}"
        )
        print()
        for row in explanation["breakdown"]:
            print(f"    {row['label']:<26} {row['value']:<18} {S.dim(row['detail'])}")
        print()
        print(f"  {S.dim(explanation['rationale'])}")
        pause()

    def show_health(self) -> None:
        with database.get_conn() as connection:
            health = insights_service.health(connection, self.user["id"])
        heading("Portfolio health score")
        if health["priced_count"] == 0:
            note("Add priced holdings to calculate a health score.")
            pause()
            return

        score_text = S.bold(f"{health['score']:.0f}/100")
        print(f"  {score_text}  grade {health['grade']}  ({health['level']})")
        print(f"  {S.dim(health['summary'])}")
        print()
        for component in health["components"]:
            bar = "â–ˆ" * int(round(component["score"] / 5))
            colour = S.lime if component["score"] >= 70 else S.amber
            print(f"    {component['label']:<22} {component['score']:>5.0f}  {colour(bar)}")
            print(f"      {S.dim(component['detail'])}")
        if health["tips"]:
            print()
            print(S.dim("  Suggestions"))
            for tip in health["tips"]:
                print(f"    - {tip}")
        pause()

    def simulator(self) -> None:
        heading("What-if investment simulator")
        note("Enter hypothetical amounts. Nothing is saved.")
        allocations: dict[str, float] = {}
        while True:
            symbol = ask("Symbol (blank to finish)").strip().upper()
            if not symbol:
                break
            stock = stock_service.get_stock(symbol)
            if stock is None:
                error(f"{symbol} is not in the dataset.")
                continue
            amount = ask_float(f"Amount for {symbol} (USD)", minimum=0)
            allocations[symbol] = allocations.get(symbol, 0.0) + amount
            if len(allocations) >= 8:
                break

        if len(allocations) < 1:
            note("No allocations entered.")
            pause()
            return

        try:
            with database.get_conn() as connection:
                result = simulator_service.simulate(
                    connection, self.user["id"], allocations
                )
        except ValueError as exc:
            error(str(exc))
            pause()
            return

        print()
        print(
            f"  Invested {S.bold(money(result['invested_total']))}"
            f"   Volatility {pct(result['portfolio_volatility'], 1)}"
            f"   Weighted return {pct(result['expected_annual_return_percent'], 1)}"
            f"   HHI {result['hhi']:.2f}"
        )
        rows = []
        for holding in result["holdings"]:
            rows.append(
                [
                    holding["symbol"],
                    holding["sector"],
                    money(holding["amount"]),
                    pct(holding["weight_percent"], 1),
                    pct(holding["annualized_return_percent"], 1),
                    pct(holding["volatility_percent"], 1),
                ]
            )
        print()
        print(
            render_table(
                ["Symbol", "Sector", "Amount", "Weight", "Return", "Vol"],
                rows,
                ["l", "l", "r", "r", "r", "r"],
            )
        )
        if result["warnings"]:
            print()
            for warning in result["warnings"]:
                print(S.amber(f"    ! {warning}"))
        note(result["note"])
        pause()

    def compare(self) -> None:
        heading("Compare stocks")
        note("Enter 2 to 5 symbols separated by commas, e.g. AAPL,MSFT,XOM")
        raw = ask("Symbols")
        symbols = [part.strip().upper() for part in raw.split(",") if part.strip()]
        try:
            with database.get_conn() as connection:
                result = comparison_service.compare(connection, symbols)
        except ValueError as exc:
            error(str(exc))
            pause()
            return

        rows = []
        for item in result["metrics"]:
            rows.append(
                [
                    item["symbol"],
                    pct(item["period_return_percent"], 2),
                    pct(item["annualized_return_percent"], 1),
                    pct(item["volatility_percent"], 1),
                    f"{item['risk_adjusted_ratio']:.2f}"
                    if item["risk_adjusted_ratio"] is not None
                    else "â€”",
                    pct(item["max_drawdown_percent"], 1),
                    f"{signed(item['best_day_percent'], 1)} / {signed(item['worst_day_percent'], 1)}",
                ]
            )
        print()
        print(
            render_table(
                ["Symbol", "Period", "Annual", "Vol", "Ratio", "MaxDD", "Best/Worst day"],
                rows,
                ["l", "r", "r", "r", "r", "r", "r"],
            )
        )

        matrix = result["correlation"]["matrix"]
        if matrix:
            print()
            print(S.dim("  Correlation matrix"))
            names = result["correlation"]["symbols"]
            header = ["    "] + [name[:6].rjust(7) for name in names]
            print("  " + "".join(header))
            for name, row in zip(names, matrix):
                cells = []
                for value in row:
                    cells.append("â€”".rjust(7) if value is None else f"{value:7.2f}")
                print("  " + name[:6].ljust(4) + "".join(cells))
        note(result["note"])
        pause()

    def watchlist(self) -> None:
        while True:
            with database.get_conn() as connection:
                items = watchlist_service.list_items(connection, self.user["id"])
            heading("Watchlist")
            if items:
                rows = []
                for item in items:
                    rows.append(
                        [
                            item["symbol"],
                            item["sector"],
                            money(item["first_price"]),
                            money(item["latest_close"]),
                            tone(item["change"], money(item["change"])),
                            tone(item["change_percent"], signed(item["change_percent"]) + "%"),
                        ]
                    )
                print()
                print(
                    render_table(
                        ["Symbol", "Sector", "First", "Latest", "Change", "%"],
                        rows,
                        ["l", "l", "r", "r", "r", "r"],
                    )
                )
            else:
                note("Nothing tracked yet.")

            choice = choose(
                [
                    ("1", "Add a symbol"),
                    ("2", "Remove a symbol"),
                    ("0", "Back"),
                ]
            )
            if choice == "0":
                return
            if choice == "1":
                symbol = ask("Symbol to track").strip().upper()
                if stock_service.get_stock(symbol) is None:
                    error(f"{symbol} is not in the dataset.")
                else:
                    with database.get_conn() as connection:
                        result = watchlist_service.add(
                            connection, self.user["id"], symbol, auth.utc_now_iso()
                        )
                    if result["added"]:
                        success(f"Tracking {symbol}.")
                    else:
                        note(f"{symbol} is already on your watchlist.")
            else:
                symbol = ask("Symbol to stop tracking").strip().upper()
                with database.get_conn() as connection:
                    removed = watchlist_service.remove(
                        connection, self.user["id"], symbol
                    )
                if removed:
                    success(f"Stopped tracking {symbol}.")
                else:
                    error(f"{symbol} is not on your watchlist.")

    def journal(self) -> None:
        with database.get_conn() as connection:
            entries = journal_service.list_entries(connection, self.user["id"], limit=50)
        heading("Investment journal")
        if not entries:
            note("Your journal is empty. Notes on buys appear here.")
            pause()
            return

        for entry in entries:
            marker = S.green("+") if entry["action"] == "buy" else S.red("âˆ’")
            action = "Bought" if entry["action"] == "buy" else "Removed"
            line = (
                f"  {marker} {action} {qty(entry['quantity'])} {entry['symbol']}"
                f" @ {money(entry['price'])}"
            )
            print(line)
            print(S.dim(f"      {entry['company_name'] or 'Unknown'} Â· {entry['created_at']}"))
            if entry["note"]:
                print(S.dim(f"      \"{entry['note']}\""))
        pause()

    def learning(self) -> None:
        while True:
            with database.get_conn() as connection:
                topics = learning_service.list_topics(connection, self.user["id"])
            heading("Learning centre")
            rows = []
            for topic in topics:
                status = (
                    "passed"
                    if topic["passed"]
                    else (f"best {pct(topic['best_score'], 0)}" if topic["best_score"] is not None else "new")
                )
                rows.append([topic["id"], topic["title"], status])
            print()
            print(render_table(["Id", "Topic", "Status"], rows, ["l", "l", "l"]))

            options = [(str(index + 1), topic["title"]) for index, topic in enumerate(topics)]
            options.append(("0", "Back"))
            choice = choose(options)
            if choice == "0":
                return
            self.take_lesson(topics[int(choice) - 1]["id"])

    def take_lesson(self, topic_id: str) -> None:
        with database.get_conn() as connection:
            topic = learning_service.get_topic(connection, self.user["id"], topic_id)
        if topic is None:
            error("Topic not found.")
            pause()
            return

        heading(topic["title"])
        for paragraph in topic["lesson"]:
            print(f"  {paragraph}\n")

        answers: dict[str, int] = {}
        for question in topic["questions"]:
            print(S.bold(f"  {question['prompt']}"))
            for index, option in enumerate(question["options"]):
                print(f"    {S.lime(chr(65 + index))}) {option}")
            while True:
                raw = ask("Answer").strip().upper()
                if raw and raw[0] in "ABC" and (ord(raw[0]) - 65) < len(question["options"]):
                    answers[question["id"]] = ord(raw[0]) - 65
                    break
                error("Choose A, B or C.")
            print()

        with database.get_conn() as connection:
            result = learning_service.grade_quiz(
                connection,
                self.user["id"],
                topic_id,
                answers,
                auth.utc_now_iso(),
            )

        verdict = S.green("Passed") if result["passed"] else S.red("Keep practising")
        print(
            f"  Score {S.bold(pct(result['score'], 0))}"
            f" Â· {result['correct_count']}/{result['total']} correct"
            f" Â· {verdict} Â· best {pct(result['best_score'], 0)}"
        )
        for item in result["feedback"]:
            mark = S.green("âœ“") if item["correct"] else S.red("Ã—")
            print(f"    {mark} {S.dim(item['explanation'])}")
        pause()

    def risk_quiz(self) -> None:
        questionnaire = risk_profile_service.questionnaire()
        heading("Risk profile questionnaire")
        note(f"{questionnaire['count']} questions Â· max score {questionnaire['max_score']}")
        answers: dict[str, int] = {}
        for question in questionnaire["questions"]:
            print(S.bold(f"\n  {question['prompt']}"))
            for index, option in enumerate(question["options"]):
                print(f"    {S.lime(str(index + 1))}) {option['label']}")
            while True:
                raw = ask("Answer").strip()
                if raw.isdigit() and 1 <= int(raw) <= len(question["options"]):
                    answers[question["id"]] = int(raw) - 1
                    break
                error("Choose a listed number.")

        try:
            result = risk_profile_service.grade(answers)
        except ValueError as exc:
            error(str(exc))
            pause()
            return

        with database.get_conn() as connection:
            connection.execute(
                "UPDATE users SET risk_profile = ? WHERE id = ?",
                (result["risk_profile"], self.user["id"]),
            )
        self.reload_user()
        success(
            f"Risk profile set to {result['risk_profile']}"
            f" (score {result['score']}/{result['max_score']})."
        )
        note("Recommendations now use this profile's volatility cap.")
        pause()

    def account_settings(self) -> None:
        heading("Account settings")
        print(
            f"  Name {self.user['name']}\n"
            f"  Email {self.user['email']}\n"
            f"  Family income {money(self.user['family_income'])}\n"
            f"  Account balance {money(self.user['account_balance'])}\n"
            f"  Experience {self.user['experience_level'] or 'not set'}\n"
            f"  Risk profile {self.user['risk_profile'] or 'not set'}"
        )
        choice = choose(
            [
                ("1", "Change experience level"),
                ("2", "Retake risk profile questionnaire"),
                ("0", "Back"),
            ]
        )
        if choice == "1":
            self.set_experience()
        elif choice == "2":
            self.risk_quiz()

    def data_quality(self) -> None:
        with database.get_conn() as connection:
            quality = insights_service.data_quality(connection)
        heading("Dataset quality report")
        print(
            f"  {quality['complete_symbols']}/{quality['total_symbols']} symbols complete"
            f" Â· {quality['trading_days']} trading days"
            f" Â· {quality['first_date']} to {quality['latest_date']}"
        )
        if quality["issues"]:
            rows = []
            for item in quality["issues"][:15]:
                rows.append(
                    [
                        item["symbol"],
                        str(item["rows"]),
                        str(item["missing_days"]),
                        str(item["duplicate_rows"]),
                        str(item["invalid_closes"]),
                    ]
                )
            print()
            print(
                render_table(
                    ["Symbol", "Rows", "Missing", "Duplicates", "Invalid"],
                    rows,
                    ["l", "r", "r", "r", "r"],
                )
            )
        else:
            note("No issues detected.")
        note(quality["note"])
        pause()


def main(argv: list[str] | None = None) -> int:
    global S
    argv = list(sys.argv[1:] if argv is None else argv)
    no_color = "--no-color" in argv
    interactive = sys.stdout.isatty()
    configure_output()
    S = Style(enabled=(not no_color) and interactive and enable_ansi())

    bootstrap()
    try:
        App().run()
    except (EOFError, KeyboardInterrupt):
        print(S.dim("\n  Interrupted."))
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

---

## `index.html`

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <meta name="theme-color" content="#040505" />
    <title>InvestIQ â€” Smart Portfolio Intelligence</title>
    <script>
      if (window.location.protocol === "file:") {
        document.addEventListener("DOMContentLoaded", function () {
          document.body.innerHTML =
            '<div style="font-family:system-ui,sans-serif;padding:40px;color:#111">' +
            "<h1>InvestIQ</h1>" +
            "<p>Please close this tab and double-click <b>START_APP.bat</b> " +
            "in the project folder. It starts the servers and opens the app at " +
            "<b>http://localhost:5174/</b>.</p>" +
            "</div>";
        });
      }
    </script>
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Instrument+Sans:ital,wght@0,400..700;1,400..700&family=Instrument+Serif:ital@1&display=swap"
      rel="stylesheet"
    />
    <link
      rel="icon"
      href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Crect width='24' height='24' fill='%23ccfe09'/%3E%3Crect x='5' y='8' width='4' height='9' fill='%23080a02'/%3E%3Crect x='15' y='5' width='4' height='7' fill='%23080a02'/%3E%3C/svg%3E"
    />
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>
```

---

## `package.json`

```json
{
  "name": "stocksage",
  "private": true,
  "version": "0.1.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "react": "^18.3.1",
    "react-dom": "^18.3.1"
  },
  "devDependencies": {
    "@vitejs/plugin-react": "^4.3.4",
    "vite": "^5.4.11"
  }
}
```

---

## `run.py`

```python
"""InvestIQ â€” Python API entry point.

Start the whole Python backend from one command:

    python run.py

This launches the FastAPI application in ``backend/app.py`` with Uvicorn and
serves the interactive docs at http://127.0.0.1:8010/docs.

Options:
    --host HOST     Bind address (default 127.0.0.1)
    --port PORT     Port (default 8010)
    --no-reload     Disable auto-reload (recommended for a demo/recording)
"""
from __future__ import annotations

import argparse
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the InvestIQ Python API.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8010)
    parser.add_argument("--no-reload", action="store_true")
    args = parser.parse_args()

    try:
        import uvicorn
    except ImportError:
        print("uvicorn is not installed. Run: pip install -r requirements.txt")
        return 1

    print(f"InvestIQ API  ->  http://{args.host}:{args.port}")
    print(f"Interactive docs  ->  http://{args.host}:{args.port}/docs")
    uvicorn.run(
        "backend.app:app",
        host=args.host,
        port=args.port,
        reload=not args.no_reload,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

---

## `src\api.js`

```javascript
const API_BASE = "/api";

async function request(path, { method = "GET", body } = {}) {
  const response = await fetch(`${API_BASE}${path}`, {
    method,
    credentials: "include",
    headers: body ? { "Content-Type": "application/json" } : undefined,
    body: body ? JSON.stringify(body) : undefined,
  });

  let data = null;
  try {
    data = await response.json();
  } catch {
    data = null;
  }

  if (!response.ok) {
    const detail = data && data.detail;
    const message =
      typeof detail === "string"
        ? detail
        : "Something went wrong. Please try again.";
    const error = new Error(message);
    error.status = response.status;
    throw error;
  }

  return data;
}

export const api = {
  me: () => request("/me"),
  updateMe: (payload) => request("/me", { method: "PATCH", body: payload }),
  register: (payload) => request("/register", { method: "POST", body: payload }),
  login: (payload) => request("/login", { method: "POST", body: payload }),
  logout: () => request("/logout", { method: "POST" }),
  searchStocks: (query) =>
    request(`/stocks/search?q=${encodeURIComponent(query)}&limit=6`),
  stockDetail: (symbol) =>
    request(`/stocks/${encodeURIComponent(symbol)}`),
  stocks: () => request("/stocks"),
  stockHistory: (symbol, limit = 260) =>
    request(`/stocks/${encodeURIComponent(symbol)}/history?limit=${limit}`),
  compare: (symbols) =>
    request(`/stocks/compare?symbols=${encodeURIComponent(symbols.join(","))}`),
  portfolio: () => request("/portfolio"),
  addHolding: (payload) => request("/holdings", { method: "POST", body: payload }),
  removeHolding: (symbol) =>
    request(`/holdings/${encodeURIComponent(symbol)}`, { method: "DELETE" }),
  journal: (limit = 50) => request(`/journal?limit=${limit}`),
  risk: () => request("/risk"),
  health: () => request("/insights/health"),
  dataQuality: () => request("/insights/data-quality"),
  recommendations: (limit = 5) => request(`/recommendations?limit=${limit}`),
  explain: (symbol) =>
    request(`/recommendations/explain/${encodeURIComponent(symbol)}`),
  whatIf: (allocations) =>
    request("/simulator/what-if", { method: "POST", body: { allocations } }),
  watchlist: () => request("/watchlist"),
  addWatch: (symbol) =>
    request("/watchlist", { method: "POST", body: { symbol } }),
  removeWatch: (symbol) =>
    request(`/watchlist/${encodeURIComponent(symbol)}`, { method: "DELETE" }),
  topics: () => request("/learning/topics"),
  topic: (topicId) => request(`/learning/topics/${topicId}`),
  progress: () => request("/learning/progress"),
  submitQuiz: (topicId, answers) =>
    request(`/learning/topics/${topicId}/quiz`, {
      method: "POST",
      body: { answers },
    }),
  riskQuestions: () => request("/risk-profile/questions"),
  submitRiskQuiz: (answers) =>
    request("/risk-profile/quiz", { method: "POST", body: { answers } }),
  nlpNews: (symbol) => request(`/nlp/news/${encodeURIComponent(symbol)}`),
  nlpQuery: (question) =>
    request("/nlp/query", { method: "POST", body: { question } }),
  nlpTokenize: (text) => request("/nlp/tokenize", { method: "POST", body: { text } }),
  trainRandomForest: () => request("/models/random-forest/train", { method: "POST" }),
};
```

---

## `src\App.jsx`

```jsx
import { useEffect, useState } from "react";
import FallingStocks from "./components/FallingStocks.jsx";
import SiteNav from "./components/SiteNav.jsx";
import TickerStrip from "./components/TickerStrip.jsx";
import LoginPage from "./components/LoginPage.jsx";
import ExperiencePage from "./components/ExperiencePage.jsx";
import Dashboard from "./components/Dashboard.jsx";
import { RandomForestCodeView } from "./components/workspace/Insights.jsx";
import { BeginnerProvider } from "./beginner.jsx";
import { api } from "./api";

function profileFromUser(user) {
  return {
    name: user?.name || "",
    familyIncome: user?.family_income ?? "",
    accountBalance: user?.account_balance ?? "",
    usedPlatform: user ? Boolean(user.used_platform) : null,
    experience: user?.experience_level || null,
  };
}

export default function App() {
  const [user, setUser] = useState(null);
  const [step, setStep] = useState(() =>
    window.location.hash === "#random-forest-code"
      ? "random-forest-code"
      : "loading"
  );

  useEffect(() => {
    let alive = true;

    api
      .me()
      .then((data) => {
        if (!alive) return;
        setUser(data);
        setStep(data.experience_level ? "dashboard" : "experience");
      })
      .catch(() => {
        if (!alive) return;
        setUser(null);
        setStep(
          window.location.hash === "#random-forest-code"
            ? "random-forest-code"
            : "login"
        );
      });

    return () => {
      alive = false;
    };
  }, []);

  const handleRegister = async (payload) => {
    const created = await api.register(payload);
    setUser(created);
    setStep("experience");
  };

  const handleSignIn = async (payload) => {
    const logged = await api.login(payload);
    setUser(logged);
    setStep(logged.experience_level ? "dashboard" : "experience");
  };

  const handleExperience = async (levelId) => {
    const updated = await api.updateMe({ experience_level: levelId });
    setUser(updated);
    setStep("dashboard");
  };

  const handleLogout = async () => {
    try {
      await api.logout();
    } catch {}
    setUser(null);
    setStep("login");
  };

  const profile = profileFromUser(user);

  return (
    <BeginnerProvider>
      <div className="app" id="top">
        <div className="bg-glow" aria-hidden="true" />
        <div className="bg-grain" aria-hidden="true" />
        <FallingStocks />

        <div className="page">
          <SiteNav />

          <main className="page-main">
            {step === "loading" && (
              <section className="shell">
                <p className="kicker">
                  <span className="kicker-index">00</span>
                  Loading workspace
                </p>
              </section>
            )}

            {step === "login" && (
              <LoginPage
                onRegister={handleRegister}
                onSignIn={handleSignIn}
                onViewRandomForest={() => {
                  window.history.replaceState(null, "", "#random-forest-code");
                  setStep("random-forest-code");
                }}
              />
            )}

            {step === "random-forest-code" && (
              <section className="shell">
                <div className="sim-actions">
                  <button type="button" className="btn-ghost btn-small" onClick={() => {
                    window.history.replaceState(null, "", "#profile");
                    setStep("login");
                  }}>
                    Back to sign in
                  </button>
                </div>
                <RandomForestCodeView canTrain={false} />
              </section>
            )}

            {step === "experience" && (
              <ExperiencePage
                profile={profile}
                onContinue={handleExperience}
                onSignOut={handleLogout}
              />
            )}

            {step === "dashboard" && user && (
              <Dashboard
                user={user}
                onLogout={handleLogout}
                onUserUpdate={setUser}
              />
            )}
          </main>

          <TickerStrip />
        </div>
      </div>
    </BeginnerProvider>
  );
}
```

---

## `src\beginner.jsx`

```jsx
import { createContext, useCallback, useContext, useMemo, useState } from "react";
import { GLOSSARY } from "./glossary";

const STORAGE_KEY = "investiq.beginner";
const BeginnerContext = createContext(null);

function initialBeginner() {
  try {
    return window.localStorage.getItem(STORAGE_KEY) !== "off";
  } catch {
    return true;
  }
}

export function BeginnerProvider({ children }) {
  const [beginner, setBeginner] = useState(initialBeginner);

  const toggle = useCallback(() => {
    setBeginner((previous) => {
      const next = !previous;
      try {
        window.localStorage.setItem(STORAGE_KEY, next ? "on" : "off");
      } catch {
        return next;
      }
      return next;
    });
  }, []);

  const value = useMemo(
    () => ({ beginner, setBeginner, toggle }),
    [beginner, toggle]
  );

  return (
    <BeginnerContext.Provider value={value}>
      {children}
    </BeginnerContext.Provider>
  );
}

export function useBeginner() {
  const value = useContext(BeginnerContext);
  if (!value) {
    return { beginner: false, setBeginner: () => {}, toggle: () => {} };
  }
  return value;
}

export function Term({ term, children }) {
  const { beginner } = useBeginner();
  const definition = GLOSSARY[term];

  if (!beginner || !definition) {
    return children ?? term;
  }

  return (
    <span className="term" tabIndex={0}>
      {children ?? term}
      <span className="term-tip" role="tooltip">
        {definition}
      </span>
    </span>
  );
}
```

---

## `src\components\Dashboard.jsx`

```jsx
import { useCallback, useEffect, useMemo, useState } from "react";
import { appConfig } from "../config";
import { useBeginner } from "../beginner.jsx";
import { api } from "../api";
import { SEGMENTS, findSegment } from "../workspace";
import WorkspaceNav from "./workspace/WorkspaceNav.jsx";
import Overview from "./workspace/Overview.jsx";
import Portfolio from "./workspace/Portfolio.jsx";
import Watchlist from "./workspace/Watchlist.jsx";
import {
  CompareView,
  ExplorerView,
  HistoryView,
} from "./workspace/Market.jsx";
import {
  DiversificationView,
  NlpQueryBar,
  RecommendationsView,
  RiskView,
  SimulatorView,
  TokenizerView,
  RandomForestCodeView,
  QuantFinanceCodeView,
} from "./workspace/Insights.jsx";
import { LearningView, ProgressView } from "./workspace/Learning.jsx";
import {
  ProfileView,
  ReportView,
  SettingsView,
} from "./workspace/Account.jsx";

export default function Dashboard({ user, onLogout, onUserUpdate }) {
  const { beginner, toggle } = useBeginner();
  const [view, setView] = useState("overview");
  const [focusSymbol, setFocusSymbol] = useState(null);
  const [data, setData] = useState({
    portfolio: null,
    risk: null,
    recommendations: null,
    health: null,
    topics: [],
  });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [reloadToken, setReloadToken] = useState(0);

  const refresh = useCallback(() => {
    setReloadToken((token) => token + 1);
  }, []);

  useEffect(() => {
    let alive = true;
    setError("");

    (async () => {
      try {
        const [portfolio, risk, recommendations, health, topicData] =
          await Promise.all([
            api.portfolio(),
            api.risk(),
            api.recommendations(5),
            api.health(),
            api.topics(),
          ]);
        if (!alive) return;
        setData({
          portfolio,
          risk,
          recommendations,
          health,
          topics: topicData.topics,
        });
      } catch (err) {
        if (alive) setError(err.message);
      } finally {
        if (alive) setLoading(false);
      }
    })();

    return () => {
      alive = false;
    };
  }, [reloadToken]);

  const navigate = useCallback((nextView, symbol = null) => {
    setView(nextView);
    setFocusSymbol(symbol);
    if (typeof window !== "undefined") {
      window.scrollTo({ top: 0, behavior: "smooth" });
    }
  }, []);

  const { segment, item } = useMemo(() => findSegment(view), [view]);

  const level = appConfig.experienceLevels.find(
    (entry) => entry.id === user?.experience_level
  );
  const profileLabel = user?.risk_profile
    ? `${user.risk_profile} risk`
    : level
      ? `${level.label} profile`
      : "Profile pending";

  const selectSegment = (next) => {
    navigate(next.items[0].id);
  };

  const renderView = () => {
    switch (view) {
      case "overview":
        return (
          <Overview user={user} data={data} onNavigate={navigate} />
        );
      case "portfolio":
        return (
          <Portfolio
            portfolio={data.portfolio}
            refresh={refresh}
            refreshToken={reloadToken}
          />
        );
      case "watchlist":
        return <Watchlist refreshToken={reloadToken} />;
      case "explorer":
        return <ExplorerView refreshToken={reloadToken} />;
      case "history":
        return <HistoryView focusSymbol={focusSymbol} />;
      case "compare":
        return <CompareView />;
      case "alerts":
        return <RiskView risk={data.risk} />;
      case "recommendations":
        return (
          <RecommendationsView
            recommendations={data.recommendations}
            focusSymbol={focusSymbol}
          />
        );
      case "diversification":
        return (
          <DiversificationView risk={data.risk} health={data.health} />
        );
      case "simulator":
        return <SimulatorView portfolio={data.portfolio} />;
      case "tokenizer":
        return <TokenizerView />;
      case "random-forest-code":
        return <RandomForestCodeView />;
      case "quant-finance-code":
        return <QuantFinanceCodeView />;
      case "basics":
      case "lessons":
      case "quizzes":
        return (
          <LearningView
            topics={data.topics}
            onRefresh={refresh}
            focus={view}
          />
        );
      case "progress":
        return <ProgressView />;
      case "report":
        return (
          <ReportView
            user={user}
            portfolio={data.portfolio}
            risk={data.risk}
            health={data.health}
            topics={data.topics}
          />
        );
      case "profile":
        return <ProfileView user={user} onUserUpdate={onUserUpdate} />;
      case "settings":
        return <SettingsView user={user} onLogout={onLogout} />;
      default:
        return <Overview user={user} data={data} onNavigate={navigate} />;
    }
  };

  return (
    <section className="shell workspace-shell">
      <div className="workspace screen-enter">
        <WorkspaceNav
          segments={SEGMENTS}
          activeSegment={segment.id}
          onSelect={selectSegment}
          user={user}
          profileLabel={profileLabel}
          onLogout={onLogout}
        />

        <div className="ws-main">
          <header className="ws-head">
            <div>
              <p className="kicker">
                <span className="kicker-index">{segment.index}</span>
                {segment.label}
              </p>
              <h1 className="display display-sm">{segment.title}</h1>
              <p className="hero-copy">{segment.description}</p>
            </div>
            <div className="ws-head-actions">
              <button
                type="button"
                className={`toggle${beginner ? " on" : ""}`}
                role="switch"
                aria-checked={beginner}
                onClick={toggle}
                title="Toggle beginner mode"
              >
                <span className="toggle-knob" />
                <span className="toggle-label">Beginner</span>
              </button>
              <span className="mono-tag">{profileLabel}</span>
            </div>
          </header>

          <nav className="ws-tabs" aria-label={`${segment.label} views`}>
            {segment.items.map((entry) => (
              <button
                key={entry.id}
                type="button"
                className={`ws-tab${entry.id === item.id ? " active" : ""}`}
                aria-current={entry.id === item.id ? "page" : undefined}
                onClick={() => navigate(entry.id)}
              >
                {entry.label}
              </button>
            ))}
          </nav>

          {error && (
            <div className="dash-error" role="alert">
              <span>{error}</span>
              <button
                type="button"
                className="btn-ghost btn-small"
                onClick={refresh}
              >
                Retry
              </button>
            </div>
          )}

          {loading && !data.portfolio ? (
            <p className="dash-loading">Loading your workspace...</p>
          ) : (
            <div className="ws-body">
            {segment.id === "insights" && <NlpQueryBar />}
            {renderView()}
          </div>
          )}
        </div>
      </div>
    </section>
  );
}
```

---

## `src\components\ExperiencePage.jsx`

```jsx
import { useState } from "react";
import { appConfig } from "../config";
import { formatCurrency } from "../utils";

const copy = appConfig.copy.experience;

export default function ExperiencePage({ profile, onContinue, onSignOut }) {
  const [selected, setSelected] = useState(profile.experience || null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const selectedLevel = appConfig.experienceLevels.find(
    (level) => level.id === selected
  );

  const proceed = async () => {
    if (!selected || busy) return;
    setBusy(true);
    setError("");
    try {
      await onContinue(selected);
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  };

  return (
    <section className="shell">
      <div className="experience-grid screen-enter">
        <aside className="exp-intro">
          <p className="kicker">
            <span className="kicker-index">02</span>
            {copy.kicker}
          </p>

          <h1 className="display display-sm">
            {copy.titleStart} <em>{copy.titleEmphasis}</em>
          </h1>

          <p className="hero-copy">{copy.description}</p>

          <dl className="profile-list">
            <div>
              <dt>Name</dt>
              <dd>{profile.name}</dd>
            </div>
            <div>
              <dt>Family income</dt>
              <dd>{formatCurrency(profile.familyIncome)}</dd>
            </div>
            <div>
              <dt>Account balance</dt>
              <dd>{formatCurrency(profile.accountBalance)}</dd>
            </div>
            <div>
              <dt>Platform history</dt>
              <dd>
                {profile.usedPlatform ? "Returning investor" : "First account"}
              </dd>
            </div>
          </dl>

          <button type="button" className="back-link" onClick={onSignOut}>
            <span aria-hidden="true">â†</span> Use a different account
          </button>
        </aside>

        <div className="level-panel">
          <div
            className="level-list"
            role="radiogroup"
            aria-label="Experience level"
          >
            {appConfig.experienceLevels.map((level, index) => {
              const active = selected === level.id;
              return (
                <button
                  key={level.id}
                  type="button"
                  role="radio"
                  aria-checked={active}
                  className={`level-row${active ? " selected" : ""}`}
                  onClick={() => setSelected(level.id)}
                >
                  <span className="level-index">
                    {String(index + 1).padStart(2, "0")}
                  </span>

                  <span className="level-main">
                    <span className="level-top">
                      <span className="level-label">{level.label}</span>
                      <span className="level-title">{level.title}</span>
                    </span>
                    <span className="level-desc">{level.description}</span>
                    <span className="level-points">
                      {level.points.map((point) => (
                        <span className="level-point" key={point}>
                          {point}
                        </span>
                      ))}
                    </span>
                  </span>

                  <span className="level-radio" aria-hidden="true" />
                </button>
              );
            })}
          </div>

          <div className="exp-actions">
            <span className="exp-hint">
              {busy
                ? "Saving your risk profile..."
                : selectedLevel
                  ? `Selected â€” ${selectedLevel.label}`
                  : "Select a level to continue"}
            </span>
            <button
              type="button"
              className="btn-lime"
              disabled={!selected || busy}
              onClick={proceed}
            >
              {busy ? "Saving..." : "Continue"}
              <span className="arrow" aria-hidden="true">
                â†—
              </span>
            </button>
          </div>
          {error && (
            <p className="error exp-error" role="alert">
              {error}
            </p>
          )}
        </div>
      </div>
    </section>
  );
}
```

---

## `src\components\FallingStocks.jsx`

```jsx
import { useMemo } from "react";
import { appConfig } from "../config";

export default function FallingStocks() {
  const chips = useMemo(() => {
    const { symbols, count } = appConfig.fallingTickers;
    return Array.from({ length: count }, (_, index) => {
      const down = Math.random() > 0.16;
      return {
        id: index,
        symbol: symbols[index % symbols.length],
        change: `${down ? "â–¼" : "â–²"} ${(Math.random() * 3.2 + 0.3).toFixed(2)}%`,
        down,
        left: Math.random() * 100,
        delay: -(Math.random() * 18),
        duration: 11 + Math.random() * 11,
        drift: (Math.random() - 0.5) * 90,
        spin: (Math.random() - 0.5) * 16,
        size: 11 + Math.random() * 5,
      };
    });
  }, []);

  return (
    <div className="falling-layer" aria-hidden="true">
      {chips.map((chip) => (
        <span
          key={chip.id}
          className={`falling-chip${chip.down ? "" : " up"}`}
          style={{
            left: `${chip.left}%`,
            "--duration": `${chip.duration}s`,
            "--delay": `${chip.delay}s`,
            "--drift": `${chip.drift}px`,
            "--spin": `${chip.spin}deg`,
            "--size": `${chip.size}px`,
          }}
        >
          <span>{chip.symbol}</span>
          <span className="chip-change">{chip.change}</span>
        </span>
      ))}
    </div>
  );
}
```

---

## `src\components\LoginPage.jsx`

```jsx
import { useState } from "react";
import { appConfig } from "../config";
import { formatCompact } from "../utils";

const copy = appConfig.copy.login;
const EMAIL_PATTERN = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

export default function LoginPage({ onRegister, onSignIn, onViewRandomForest }) {
  const [mode, setMode] = useState("create");
  const [form, setForm] = useState({
    name: "",
    email: "",
    password: "",
    familyIncome: "",
    accountBalance: "",
    usedPlatform: null,
  });
  const [errors, setErrors] = useState({});
  const [serverError, setServerError] = useState("");
  const [busy, setBusy] = useState(false);

  const isCreate = mode === "create";

  const update = (key, value) => {
    setForm((prev) => ({ ...prev, [key]: value }));
    setErrors((prev) => ({ ...prev, [key]: undefined }));
    setServerError("");
  };

  const switchMode = (next) => {
    if (next === mode) return;
    setMode(next);
    setErrors({});
    setServerError("");
  };

  const validate = () => {
    const next = {};

    if (isCreate && form.name.trim().length < 2) {
      next.name = "Please enter your full name.";
    }
    if (!EMAIL_PATTERN.test(form.email.trim())) {
      next.email = "Enter a valid email address.";
    }
    if (isCreate && form.password.length < 8) {
      next.password = "Use at least 8 characters.";
    }

    if (isCreate) {
      if (!(Number(form.familyIncome) > 0)) {
        next.familyIncome = "Enter your family's annual income.";
      }
      if (!(Number(form.accountBalance) >= appConfig.minAccountBalance)) {
        next.accountBalance = `Enter at least ${formatCompact(
          appConfig.minAccountBalance
        )} to start.`;
      }
      if (form.usedPlatform === null) {
        next.usedPlatform = "Let us know if you've invested before.";
      }
    }

    setErrors(next);
    return Object.keys(next).length === 0;
  };

  const submit = async (event) => {
    event.preventDefault();
    if (busy) return;
    setServerError("");
    if (!validate()) return;

    setBusy(true);
    try {
      if (isCreate) {
        await onRegister({
          name: form.name.trim(),
          email: form.email.trim(),
          password: form.password,
          family_income: Number(form.familyIncome),
          account_balance: Number(form.accountBalance),
          used_platform: form.usedPlatform,
        });
      } else {
        await onSignIn({
          email: form.email.trim(),
          password: form.password,
        });
      }
    } catch (error) {
      setServerError(
        error.status === 401
          ? "Email or password does not match an account. If you have not created a profile yet, choose Create profile. This app does not have password reset enabled."
          : error.message
      );
    } finally {
      setBusy(false);
    }
  };

  return (
    <section className="shell">
      <div className="login-grid">
        <div className="hero">
          <p className="kicker">
            <span className="kicker-index">01</span>
            {copy.kicker}
          </p>

          <h1 className="display">
            {copy.titleStart} <em>{copy.titleEmphasis}</em>{" "}
            {copy.titleEnd}
          </h1>

          <p className="hero-copy">{copy.description}</p>

          <div className="hero-stats">
            {copy.stats.map((stat) => (
              <div className="stat" key={stat.label}>
                <span className="stat-value">{stat.value}</span>
                <span className="stat-label">{stat.label}</span>
              </div>
            ))}
          </div>

          <div className="trust">
            <span className="trust-label">{copy.dataNote}</span>
            <div className="trust-logos">
              {copy.trustLogos.map((logo) => (
                <span className="trust-logo" key={logo}>
                  {logo}
                </span>
              ))}
            </div>
          </div>
        </div>

        <form
          id="profile"
          className="form-panel screen-enter"
          onSubmit={submit}
          noValidate
        >
          <div className="mode-toggle" role="tablist" aria-label="Account mode">
            <button
              type="button"
              role="tab"
              aria-selected={isCreate}
              className={isCreate ? "active" : ""}
              onClick={() => switchMode("create")}
            >
              Create profile
            </button>
            <button
              type="button"
              role="tab"
              aria-selected={!isCreate}
              className={!isCreate ? "active" : ""}
              onClick={() => switchMode("signin")}
            >
              Sign in
            </button>
          </div>

          <div className="panel-head">
            <h2>{isCreate ? copy.formTitle : "Welcome back"}</h2>
            <span className="mono-tag">{isCreate ? copy.formTag : "02 / 02"}</span>
          </div>
          <p className="panel-sub">
            {isCreate
              ? copy.formSub
              : "Sign in with the email and password you registered with."}
          </p>

          {isCreate && (
            <div className="field">
              <label className="field-label" htmlFor="name">
                Full name
              </label>
              <div className={`input-line${errors.name ? " invalid" : ""}`}>
                <input
                  id="name"
                  name="name"
                  type="text"
                  placeholder="e.g. Aarav Mehta"
                  autoComplete="name"
                  value={form.name}
                  onChange={(event) => update("name", event.target.value)}
                />
              </div>
              {errors.name && (
                <p className="error" role="alert">
                  {errors.name}
                </p>
              )}
            </div>
          )}

          <div className="field">
            <label className="field-label" htmlFor="email">
              Email
            </label>
            <div className={`input-line${errors.email ? " invalid" : ""}`}>
              <input
                id="email"
                name="email"
                type="email"
                placeholder="you@example.com"
                autoComplete="email"
                value={form.email}
                onChange={(event) => update("email", event.target.value)}
              />
            </div>
            {errors.email && (
              <p className="error" role="alert">
                {errors.email}
              </p>
            )}
          </div>

          <div className="field">
            <label className="field-label" htmlFor="password">
              Password
            </label>
            <div className={`input-line${errors.password ? " invalid" : ""}`}>
              <input
                id="password"
                name="password"
                type="password"
                placeholder="At least 8 characters"
                autoComplete={isCreate ? "new-password" : "current-password"}
                value={form.password}
                onChange={(event) => update("password", event.target.value)}
              />
            </div>
            {errors.password && (
              <p className="error" role="alert">
                {errors.password}
              </p>
            )}
          </div>

          {isCreate && (
            <>
              <div className="field-row">
                <div className="field">
                  <label className="field-label" htmlFor="familyIncome">
                    Family annual income
                  </label>
                  <div
                    className={`input-line${
                      errors.familyIncome ? " invalid" : ""
                    }`}
                  >
                    <span className="prefix">{appConfig.currency}</span>
                    <input
                      id="familyIncome"
                      name="familyIncome"
                      type="number"
                      inputMode="numeric"
                      min="0"
                      step="1000"
                      placeholder="12,00,000"
                      value={form.familyIncome}
                      onChange={(event) =>
                        update("familyIncome", event.target.value)
                      }
                    />
                  </div>
                  {errors.familyIncome && (
                    <p className="error" role="alert">
                      {errors.familyIncome}
                    </p>
                  )}
                </div>

                <div className="field">
                  <label className="field-label" htmlFor="accountBalance">
                    Account balance
                  </label>
                  <div
                    className={`input-line${
                      errors.accountBalance ? " invalid" : ""
                    }`}
                  >
                    <span className="prefix">{appConfig.currency}</span>
                    <input
                      id="accountBalance"
                      name="accountBalance"
                      type="number"
                      inputMode="numeric"
                      min="0"
                      step="1000"
                      placeholder="1,00,000"
                      value={form.accountBalance}
                      onChange={(event) =>
                        update("accountBalance", event.target.value)
                      }
                    />
                  </div>
                  {errors.accountBalance && (
                    <p className="error" role="alert">
                      {errors.accountBalance}
                    </p>
                  )}
                </div>
              </div>

              <div className="field">
                <span className="field-label">
                  Have you used a stock platform before?
                </span>
                <div
                  className="choice-row"
                  role="radiogroup"
                  aria-label="Stock platform experience"
                >
                  <button
                    type="button"
                    role="radio"
                    aria-checked={form.usedPlatform === true}
                    className={form.usedPlatform === true ? "active" : ""}
                    onClick={() => update("usedPlatform", true)}
                  >
                    Yes, I have
                  </button>
                  <button
                    type="button"
                    role="radio"
                    aria-checked={form.usedPlatform === false}
                    className={form.usedPlatform === false ? "active" : ""}
                    onClick={() => update("usedPlatform", false)}
                  >
                    No, I&apos;m new
                  </button>
                </div>
                {errors.usedPlatform && (
                  <p className="error" role="alert">
                    {errors.usedPlatform}
                  </p>
                )}
              </div>
            </>
          )}

          {serverError && (
            <p className="error server-error" role="alert">
              {serverError}
            </p>
          )}

          <button type="submit" className="btn-lime btn-block" disabled={busy}>
            {busy ? "Working..." : isCreate ? "Continue" : "Sign in"}
            <span className="arrow" aria-hidden="true">
              â†—
            </span>
          </button>

          <p className="form-note">
            Sessions use a secure, HttpOnly cookie. Market analysis stays
            historical â€” no live trading.
          </p>
          <button
            type="button"
            className="btn-lime btn-small"
            onClick={onViewRandomForest}
          >
            View Random Forest algorithm code
          </button>
        </form>
      </div>
    </section>
  );
}
```

---

## `src\components\SiteNav.jsx`

```jsx
import { appConfig } from "../config";

export default function SiteNav() {
  return (
    <header className="nav">
      <div className="nav-inner">
        <a
          className="brand"
          href="#top"
          onClick={(event) => event.preventDefault()}
        >
          <span className="brand-mark" aria-hidden="true">
            <svg width="12" height="12" viewBox="0 0 24 24" fill="none">
              <rect x="4" y="8" width="6" height="12" fill="currentColor" />
              <rect x="14" y="4" width="6" height="8" fill="currentColor" />
            </svg>
          </span>
          <span className="brand-word">
            {appConfig.brand.name}
            <span className="brand-tag">{appConfig.brand.tagline}</span>
          </span>
        </a>

        <nav className="nav-links" aria-label="Main navigation">
          {appConfig.navLinks.map((link) => (
            <a
              key={link}
              href="#top"
              onClick={(event) => event.preventDefault()}
            >
              {link}
            </a>
          ))}
        </nav>

        <div className="nav-actions">
          <a className="btn-lime btn-nav" href="#profile">
            Get started
            <span className="arrow" aria-hidden="true">
              â†—
            </span>
          </a>
        </div>
      </div>
    </header>
  );
}
```

---

## `src\components\TickerStrip.jsx`

```jsx
import { appConfig } from "../config";

export default function TickerStrip() {
  const items = appConfig.tickerItems;

  return (
    <footer className="ticker" aria-hidden="true">
      <div className="ticker-track">
        {[0, 1].map((group) => (
          <div className="ticker-group" key={group}>
            {items.map((item) => (
              <span className="ticker-item" key={`${group}-${item.symbol}`}>
                <b>{item.symbol}</b>
                <span className="ticker-value">{item.value}</span>
                <span className={`ticker-change ${item.direction}`}>
                  {item.change}
                </span>
                <span className="ticker-sep">/</span>
              </span>
            ))}
          </div>
        ))}
      </div>
    </footer>
  );
}
```

---

## `src\components\workspace\Account.jsx`

```jsx
import { useEffect, useState } from "react";
import { Term, useBeginner } from "../../beginner.jsx";
import { api } from "../../api";
import { formatCurrency, formatMarket, formatPercent } from "../../utils";
import { Panel } from "./parts.jsx";

export function ReportView({ user, portfolio, risk, health, topics }) {
  const [quality, setQuality] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    let alive = true;
    api
      .dataQuality()
      .then((data) => {
        if (alive) setQuality(data);
      })
      .catch((err) => {
        if (alive) setError(err.message);
      });
    return () => {
      alive = false;
    };
  }, []);

  const completed = topics.filter((topic) => topic.passed).length;

  return (
    <div className="panel-stack">
      <Panel
        title="Portfolio report"
        tag={health ? `Grade ${health.grade}` : ""}
        sub="A one-page summary of value, risk, diversification and learning progress."
      >
        <dl className="mini-stats">
          <div>
            <dt>Investor</dt>
            <dd>{user?.name}</dd>
          </div>
          <div>
            <dt>Portfolio value</dt>
            <dd>{formatMarket(portfolio?.total_value)}</dd>
          </div>
          <div>
            <dt>Cost basis</dt>
            <dd>{formatMarket(portfolio?.total_cost)}</dd>
          </div>
          <div>
            <dt>
              <Term term="unrealized p/l">Unrealized P/L</Term>
            </dt>
            <dd>{formatMarket(portfolio?.total_pl)}</dd>
          </div>
          <div>
            <dt>Health score</dt>
            <dd>{health ? `${health.score.toFixed(0)} (${health.grade})` : "â€”"}</dd>
          </div>
          <div>
            <dt>Risk level</dt>
            <dd>{risk?.risk_level || "â€”"}</dd>
          </div>
          <div>
            <dt>Risk profile</dt>
            <dd>{user?.risk_profile || "Not set"}</dd>
          </div>
          <div>
            <dt>Lessons passed</dt>
            <dd>
              {completed} / {topics.length}
            </dd>
          </div>
        </dl>

        {health && (
          <p className="panel-note">
            {health.summary} Data as of {health.as_of || "â€”"}. Historical 2017
            dataset, not investment advice.
          </p>
        )}
      </Panel>

      <Panel
        title="Data quality monitor"
        tag={
          quality
            ? `${quality.complete_symbols}/${quality.total_symbols} complete`
            : ""
        }
        sub="Checks every symbol against the dataset's full trading calendar for gaps, duplicates and invalid closes."
      >
        {error && <p className="error">{error}</p>}
        {!quality ? (
          <p className="dash-loading">Auditing dataset...</p>
        ) : (
          <>
            <dl className="mini-stats">
              <div>
                <dt>Date range</dt>
                <dd>
                  {quality.first_date} â†’ {quality.latest_date}
                </dd>
              </div>
              <div>
                <dt>Trading days</dt>
                <dd>{quality.trading_days}</dd>
              </div>
              <div>
                <dt>Incomplete symbols</dt>
                <dd>{quality.incomplete_symbols}</dd>
              </div>
            </dl>

            <div className="table-wrap">
              <table className="data-table">
                <thead>
                  <tr>
                    <th>Symbol</th>
                    <th>Rows</th>
                    <th>Missing days</th>
                    <th>Duplicates</th>
                    <th>Invalid closes</th>
                    <th>Status</th>
                  </tr>
                </thead>
                <tbody>
                  {quality.symbols.map((item) => (
                    <tr key={item.symbol}>
                      <td>
                        <span className="row-symbol">{item.symbol}</span>
                        <span className="row-company">{item.company_name}</span>
                      </td>
                      <td className="num">{item.rows}</td>
                      <td className="num">{item.missing_days}</td>
                      <td className="num">{item.duplicate_rows}</td>
                      <td className="num">{item.invalid_closes}</td>
                      <td className="num">
                        {item.complete ? (
                          <span className="badge">Complete</span>
                        ) : (
                          <span className="chip chip-warn">Review</span>
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            <p className="panel-note">{quality.note}</p>
          </>
        )}
      </Panel>
    </div>
  );
}

export function ProfileView({ user, onUserUpdate }) {
  const [questions, setQuestions] = useState([]);
  const [answers, setAnswers] = useState({});
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    let alive = true;
    api
      .riskQuestions()
      .then((data) => {
        if (alive) setQuestions(data.questions);
      })
      .catch((err) => {
        if (alive) setError(err.message);
      });
    return () => {
      alive = false;
    };
  }, []);

  const submit = async () => {
    if (questions.some((question) => answers[question.id] === undefined)) {
      setError("Answer every question before submitting.");
      return;
    }
    setBusy(true);
    setError("");
    try {
      const data = await api.submitRiskQuiz(answers);
      setResult(data);
      onUserUpdate(data.user);
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="panel-stack">
      <Panel
        title="My profile"
        tag={user?.risk_profile ? `${user.risk_profile} profile` : "Profile"}
        sub="Your details and a voluntary questionnaire that sets the volatility cap used by recommendations."
      >
        <dl className="mini-stats">
          <div>
            <dt>Name</dt>
            <dd>{user?.name}</dd>
          </div>
          <div>
            <dt>Email</dt>
            <dd>{user?.email}</dd>
          </div>
          <div>
            <dt>Family income</dt>
            <dd>{formatCurrency(user?.family_income)}</dd>
          </div>
          <div>
            <dt>Account balance</dt>
            <dd>{formatCurrency(user?.account_balance)}</dd>
          </div>
          <div>
            <dt>Experience level</dt>
            <dd>{user?.experience_level || "Not set"}</dd>
          </div>
          <div>
            <dt>
              <Term term="risk profile">Risk profile</Term>
            </dt>
            <dd>{user?.risk_profile || "Not set"}</dd>
          </div>
        </dl>
      </Panel>

      <Panel
        title="Risk profile questionnaire"
        tag={result ? result.risk_profile : ""}
        sub="Four questions. Your answers map to a conservative, moderate or aggressive profile and override the experience default."
      >
        {questions.map((question, index) => (
          <div className="quiz-question" key={question.id}>
            <p className="quiz-prompt">
              <span className="quiz-index">
                {String(index + 1).padStart(2, "0")}
              </span>
              {question.prompt}
            </p>
            <div className="option-list" role="radiogroup">
              {question.options.map((option, optionIndex) => {
                const selected = answers[question.id] === optionIndex;
                return (
                  <button
                    key={option.label}
                    type="button"
                    role="radio"
                    aria-checked={selected}
                    className={`option${selected ? " selected" : ""}`}
                    onClick={() => {
                      setAnswers((previous) => ({
                        ...previous,
                        [question.id]: optionIndex,
                      }));
                      setError("");
                    }}
                  >
                    <span className="option-mark">
                      {String.fromCharCode(65 + optionIndex)}
                    </span>
                    {option.label}
                  </button>
                );
              })}
            </div>
          </div>
        ))}

        {error && <p className="error">{error}</p>}

        {result && (
          <div className="quiz-result">
            <div className="quiz-result-head">
              <span className="quiz-score pass">
                {result.risk_profile}
              </span>
              <span className="quiz-verdict">
                Score {result.score}/{result.max_score}
              </span>
            </div>
            <ul className="feedback-list">
              {result.answers.map((item) => (
                <li className="feedback correct" key={item.question_id}>
                  <span className="feedback-mark">âœ“</span>
                  <span>
                    <b>{item.label}</b>
                    <span className="feedback-text">
                      {item.score} point{item.score === 1 ? "" : "s"}
                    </span>
                  </span>
                </li>
              ))}
            </ul>
          </div>
        )}

        <div className="quiz-actions">
          <span className="exp-hint">
            {Object.keys(answers).length}/{questions.length} answered
          </span>
          <button
            type="button"
            className="btn-lime btn-small"
            onClick={submit}
            disabled={busy || questions.length === 0}
          >
            {busy ? "Saving..." : "Save risk profile"}
          </button>
        </div>
      </Panel>
    </div>
  );
}

export function SettingsView({ user, onLogout }) {
  const { beginner, toggle } = useBeginner();

  return (
    <div className="panel-stack">
      <Panel
        title="Settings"
        tag="Preferences"
        sub="Beginner mode adds plain-language definitions to technical terms across the workspace."
      >
        <div className="setting-row">
          <div>
            <span className="setting-title">Beginner mode</span>
            <p className="panel-note">
              {beginner
                ? "On â€” dotted terms show a definition on hover or focus."
                : "Off â€” technical terms are shown without explanations."}
            </p>
          </div>
          <button
            type="button"
            className={`toggle${beginner ? " on" : ""}`}
            role="switch"
            aria-checked={beginner}
            onClick={toggle}
          >
            <span className="toggle-knob" />
          </button>
        </div>

        <div className="setting-row">
          <div>
            <span className="setting-title">Dataset</span>
            <p className="panel-note">
              Imported 2017 daily closes for 31 US stocks. Historical analysis
              only â€” never live quotes.
            </p>
          </div>
          <span className="mono-tag">2017</span>
        </div>
      </Panel>

      <Panel
        title="Account"
        tag={user?.email}
        sub="Sessions use a secure, HttpOnly cookie and expire after seven days."
      >
        <button type="button" className="btn-ghost" onClick={onLogout}>
          Sign out
        </button>
      </Panel>
    </div>
  );
}
```

---

## `src\components\workspace\Insights.jsx`

```jsx
import { useEffect, useMemo, useState } from "react";
import { Term } from "../../beginner.jsx";
import { api } from "../../api";
import {
  formatMarket,
  formatPercent,
  formatSignedPercent,
} from "../../utils";
import { HealthCard, Panel, RecCard } from "./parts.jsx";
import randomForestAlgorithm from "../../../backend/algorithms/random_forest.py?raw";
import randomForestPrediction from "../../../backend/services/random_forest_service.py?raw";
import randomForestTraining from "../../../backend/services/model_training_service.py?raw";
import randomForestRunner from "../../../train_random_forest.py?raw";
import marketMathSource from "../../../backend/services/market_math.py?raw";
import portfolioSource from "../../../backend/services/portfolio_service.py?raw";
import riskSource from "../../../backend/services/risk_service.py?raw";
import recommendationSource from "../../../backend/services/recommendation_service.py?raw";
import comparisonSource from "../../../backend/services/comparison_service.py?raw";
import simulatorSource from "../../../backend/services/simulator_service.py?raw";

export function RiskView({ risk }) {
  if (!risk) return <p className="dash-loading">Analysing risk...</p>;

  return (
    <div className="panel-stack">
      <Panel
        title="Risk alerts"
        tag={`Level ${risk.risk_level}`}
        sub={
          <>
            Volatility, <Term term="hhi">HHI</Term>, position size and sector
            exposure are recomputed from your current holdings.
          </>
        }
      >
        {risk.priced_count === 0 ? (
          <p className="empty">
            Add priced holdings to see volatility, concentration and alerts.
          </p>
        ) : (
          <>
            <div className="risk-stats">
              <div>
                <span className="risk-value">
                  {formatPercent(risk.portfolio_volatility, 1)}
                </span>
                <span className="risk-label">
                  <Term term="volatility">Portfolio volatility</Term>
                </span>
              </div>
              <div>
                <span className="risk-value">{risk.hhi.toFixed(2)}</span>
                <span className="risk-label">
                  <Term term="hhi">HHI concentration</Term>
                </span>
              </div>
              <div>
                <span className="risk-value">
                  {risk.effective_positions.toFixed(1)}
                </span>
                <span className="risk-label">
                  <Term term="effective positions">Effective positions</Term>
                </span>
              </div>
            </div>

            {risk.alerts.length > 0 ? (
              <ul className="alert-list">
                {risk.alerts.map((alert) => (
                  <li
                    className={`alert alert-${alert.severity}`}
                    key={`${alert.alert_type}-${alert.message}`}
                  >
                    <span className="alert-type">
                      {alert.alert_type.replaceAll("_", " ")}
                    </span>
                    <span>{alert.message}</span>
                  </li>
                ))}
              </ul>
            ) : (
              <p className="empty">No risk alerts. Nicely balanced.</p>
            )}

            {risk.unpriced_count > 0 && (
              <p className="panel-note">
                {risk.unpriced_count} holding
                {risk.unpriced_count === 1 ? " has" : "s have"} no price in the
                dataset.
              </p>
            )}

            <div className="table-wrap">
              <table className="data-table">
                <thead>
                  <tr>
                    <th>Holding</th>
                    <th>Weight</th>
                    <th>Volatility</th>
                    <th>Observations</th>
                  </tr>
                </thead>
                <tbody>
                  {risk.holdings.map((holding) => (
                    <tr key={holding.symbol}>
                      <td className="row-symbol">{holding.symbol}</td>
                      <td className="num">
                        {formatPercent(holding.weight_percent, 1)}
                      </td>
                      <td className="num">
                        {formatPercent(holding.volatility_percent, 1)}
                      </td>
                      <td className="num">{holding.observations}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </>
        )}
      </Panel>
    </div>
  );
}

export function DiversificationView({ risk, health }) {
  return (
    <div className="panel-stack">
      <Panel
        title="Portfolio health"
        tag={health ? `Grade ${health.grade}` : ""}
        sub={
          <>
            A blended score across diversification, concentration, sector
            balance and <Term term="volatility">volatility</Term>.
          </>
        }
      >
        <HealthCard health={health} />
      </Panel>

      <Panel
        title="Sector spread"
        tag={
          risk ? `${risk.sector_weights.length} sector groups` : ""
        }
        sub={
          <>
            <Term term="sector weight">Sector weight</Term> across the priced
            part of the portfolio. The recommendation engine penalises sectors
            at 50% or more.
          </>
        }
      >
        {risk && risk.sector_weights.length > 0 ? (
          <div className="sector-list">
            {risk.sector_weights.map((sector) => (
              <div className="sector-row" key={sector.sector}>
                <span className="sector-name">{sector.sector}</span>
                <span className="bar-track">
                  <span
                    className={`bar-fill${
                      sector.weight_percent >= 50 ? " warn" : ""
                    }`}
                    style={{
                      width: `${Math.min(sector.weight_percent, 100)}%`,
                    }}
                  />
                </span>
                <span className="num">
                  {formatPercent(sector.weight_percent, 1)}
                </span>
              </div>
            ))}
          </div>
        ) : (
          <p className="empty">Add holdings to see the sector breakdown.</p>
        )}

        {risk && risk.priced_count > 0 && (
          <dl className="mini-stats">
            <div>
              <dt>
                <Term term="concentration">Largest position</Term>
              </dt>
              <dd>
                {formatPercent(risk.max_position_percent, 1)} (
                {risk.max_position_symbol})
              </dd>
            </div>
            <div>
              <dt>Effective positions</dt>
              <dd>{risk.effective_positions.toFixed(1)}</dd>
            </div>
            <div>
              <dt>Priced / total</dt>
              <dd>
                {risk.priced_count} / {risk.priced_count + risk.unpriced_count}
              </dd>
            </div>
          </dl>
        )}
      </Panel>
    </div>
  );
}

function ExplainBlock({ explanation, onClose }) {
  return (
    <div className="explain-block">
      <div className="explain-head">
        <div>
          <span className="explain-title">
            Why {explanation.symbol} scored {explanation.score.toFixed(2)}
          </span>
          <p className="panel-note">
            {explanation.company_name} Â· {explanation.profile} profile Â·{" "}
            {explanation.eligible
              ? `rank ${explanation.rank} of ${explanation.total_candidates}`
              : "excluded by volatility cap"}
          </p>
        </div>
        <button type="button" className="icon-btn" onClick={onClose}>
          Ã—
        </button>
      </div>

      <ul className="explain-list">
        {explanation.breakdown.map((row) => (
          <li className="explain-row" key={row.key}>
            <span className="explain-label">{row.label}</span>
            <span className="explain-value">{row.value}</span>
            <span className="explain-detail">{row.detail}</span>
          </li>
        ))}
      </ul>

      <p className="explain-rationale">{explanation.rationale}</p>
    </div>
  );
}

export function NlpQueryBar() {
  const [question, setQuestion] = useState("");
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  const ask = async (event) => {
    event.preventDefault();
    const trimmed = question.trim();
    if (!trimmed || busy) return;
    setBusy(true);
    setError("");
    try {
      setResult(await api.nlpQuery(trimmed));
    } catch (err) {
      setError(err.message);
      setResult(null);
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="nlp-query">
      <form className="field" onSubmit={ask}>
        <label className="field-label" htmlFor="nlpQuery">
          Ask InvestIQ
        </label>
        <div className="input-line">
          <input
            id="nlpQuery"
            type="text"
            autoComplete="off"
            placeholder='e.g. "Which conservative stock has the lowest volatility?" or "Why does AABA have a penalty?"'
            value={question}
            onChange={(event) => setQuestion(event.target.value)}
          />
          <button type="submit" className="btn-lime btn-small" disabled={busy}>
            {busy ? "Thinking..." : "Ask"}
          </button>
        </div>
      </form>

      {error && <p className="error">{error}</p>}

      {result && (
        <div className="explain-block">
          <p className="explain-rationale">{result.answer}</p>
          {result.tokens && result.tokens.length > 0 && (
            <p className="panel-note">
              Tokens: {result.tokens.join(", ")}
            </p>
          )}
          {result.entities && (
            <p className="panel-note">
              Detected:
              {result.entities.tickers.length > 0
                ? ` ticker ${result.entities.tickers.join(", ")}`
                : " no ticker"}
              {result.entities.profile ? ` Â· ${result.entities.profile}` : ""}
              {result.entities.metrics.length > 0
                ? ` Â· ${result.entities.metrics.join(", ")}`
                : ""}
              {result.intent && result.intent.metric
                ? ` Â· intent ${result.intent.kind}/${result.intent.metric}`
                : ""}
            </p>
          )}
        </div>
      )}
    </div>
  );
}

function TokenGroup({ title, tokens, emptyText }) {
  return (
    <section className="token-group" aria-label={title}>
      <div className="token-group-head">
        <h3>{title}</h3>
        <span>{tokens.length} {tokens.length === 1 ? "item" : "items"}</span>
      </div>
      {tokens.length > 0 ? (
        <div className="token-list">
          {tokens.map((token, index) => (
            <code className="token-chip" key={`${token}-${index}`}>
              {token}
            </code>
          ))}
        </div>
      ) : (
        <p className="token-empty">{emptyText}</p>
      )}
    </section>
  );
}

export function TokenizerView() {
  const [text, setText] = useState("");
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  const tokenizeText = async (event) => {
    event.preventDefault();
    const input = text.trim();
    if (!input || busy) return;

    setBusy(true);
    setError("");
    try {
      setResult(await api.nlpTokenize(input));
    } catch (err) {
      setError(err.message);
      setResult(null);
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="panel-stack">
      <Panel
        title="Text tokenizer"
        tag="NLP TOOL"
        sub="See how a sentence is cleaned and split into words and character fragments."
      >
        <form className="tokenizer-form" onSubmit={tokenizeText}>
          <label className="field-label" htmlFor="tokenizerText">
            Text to analyze
          </label>
          <textarea
            id="tokenizerText"
            className="tokenizer-textarea"
            maxLength={10000}
            placeholder="Try: Strong growth, but volatility remains high."
            value={text}
            onChange={(event) => {
              setText(event.target.value);
              setResult(null);
              setError("");
            }}
          />
          <div className="tokenizer-actions">
            <span className="panel-note">{text.length.toLocaleString()} / 10,000 characters</span>
            <button
              type="submit"
              className="btn-lime btn-small"
              disabled={busy || !text.trim()}
            >
              {busy ? "Tokenizing..." : "Analyze text"}
            </button>
          </div>
        </form>

        {error && <p className="error" role="alert">{error}</p>}

        {result ? (
          <div className="tokenizer-results" aria-live="polite">
            <div className="tokenizer-summary">
              <div>
                <span className="field-label">Rule-based sentiment</span>
                <strong className={`token-sentiment sentiment-${result.sentiment.label}`}>
                  {result.sentiment.label}
                </strong>
              </div>
              <span className="panel-note">
                Score {result.sentiment.score.toFixed(2)} Â· {result.sentiment.bullish_hits} bullish Â· {result.sentiment.bearish_hits} bearish
              </span>
            </div>
            <TokenGroup
              title="Words"
              tokens={result.raw_tokens}
              emptyText="No words found in this text."
            />
            <TokenGroup
              title="Words without stopwords"
              tokens={result.tokens}
              emptyText="All words were removed as stopwords."
            />
            <TokenGroup
              title="Subwords"
              tokens={result.subwords}
              emptyText="No subwords generated."
            />
            <p className="panel-note">Sentiment is a simple word-list demonstration, not investment advice.</p>
          </div>
        ) : (
          <p className="token-empty">Enter text above to see the tokenizer output.</p>
        )}
      </Panel>
    </div>
  );
}

export function RandomForestCodeView({ canTrain = true }) {
  const [training, setTraining] = useState(false);
  const [trainingResult, setTrainingResult] = useState(null);
  const [trainingError, setTrainingError] = useState("");

  const trainModel = async () => {
    if (training) return;
    setTraining(true);
    setTrainingError("");
    try {
      setTrainingResult(await api.trainRandomForest());
    } catch (error) {
      setTrainingResult(null);
      setTrainingError(error.message);
    } finally {
      setTraining(false);
    }
  };

  return (
    <div className="panel-stack">
      <Panel
        title="Random Forest training code"
        tag="PYTHON SOURCE"
        sub="The code below is loaded from the projectâ€™s Python files, so the site shows the implementation used by the backend."
      >
        {canTrain && <div className="model-train-panel">
          <div>
            <h3>Train the model</h3>
            <p className="panel-note">
              Train one 100-tree model per stock, evaluate on later dates, then save the fitted models locally.
            </p>
          </div>
          <button
            type="button"
            className="btn-lime btn-small"
            onClick={trainModel}
            disabled={training}
          >
            {training ? "Training models..." : "Train Random Forest"}
          </button>
        </div>}

        {!canTrain && (
          <div className="model-train-result" aria-live="polite">
            <h3>Previously trained model</h3>
            <div className="risk-stats">
              <div>
                <span className="risk-value">31</span>
                <span className="risk-label">Stock models saved</span>
              </div>
              <div>
                <span className="risk-value">1,519</span>
                <span className="risk-label">Holdout windows</span>
              </div>
              <div>
                <span className="risk-value">49.37%</span>
                <span className="risk-label">Direction accuracy</span>
              </div>
            </div>
            <p className="panel-note">Holdout MAE 0.008181 Â· mean baseline MAE 0.007498</p>
            <p className="panel-note">The trained models are saved in backend/data/random_forest_models.pkl. Training used 100 trees per stock and the previous five daily returns as features.</p>
            <p className="panel-note">The holdout results are worse than the simple baseline, so this is an educational model rather than a reliable forecast.</p>
          </div>
        )}

        {trainingError && <p className="error" role="alert">{trainingError}</p>}
        {trainingResult && (
          <div className="model-train-result" aria-live="polite">
            <div className="risk-stats">
              <div>
                <span className="risk-value">{trainingResult.symbols_trained}</span>
                <span className="risk-label">Stocks trained</span>
              </div>
              <div>
                <span className="risk-value">{trainingResult.holdout_windows.toLocaleString()}</span>
                <span className="risk-label">Holdout windows</span>
              </div>
              <div>
                <span className="risk-value">{(trainingResult.direction_accuracy * 100).toFixed(1)}%</span>
                <span className="risk-label">Direction accuracy</span>
              </div>
            </div>
            <p className="panel-note">
              Model MAE {trainingResult.model_mae} Â· mean baseline MAE {trainingResult.baseline_mae}
            </p>
            <p className="panel-note">Saved model: {trainingResult.model_file}</p>
            <p className="panel-note">{trainingResult.note}</p>
          </div>
        )}

        <section className="source-block">
          <div className="source-head">
            <h3>Model prediction</h3>
            <code>backend/services/random_forest_service.py</code>
          </div>
          <pre className="source-code"><code>{randomForestPrediction}</code></pre>
        </section>

        <section className="source-block">
          <div className="source-head">
            <h3>Model training and evaluation</h3>
            <code>backend/services/model_training_service.py</code>
          </div>
          <pre className="source-code"><code>{randomForestTraining}</code></pre>
        </section>

        <section className="source-block">
          <div className="source-head">
            <h3>Run model training without site sign-in</h3>
            <code>train_random_forest.py</code>
          </div>
          <p className="panel-note">
            From the project folder, run <code>.venv\Scripts\python.exe train_random_forest.py</code>.
            It trains the models from the local historical database and saves the fitted model artifact.
          </p>
          <pre className="source-code"><code>{randomForestRunner}</code></pre>
        </section>

        <section className="source-block">
          <div className="source-head">
            <h3>Random Forest algorithm</h3>
            <code>backend/algorithms/random_forest.py</code>
          </div>
          <pre className="source-code"><code>{randomForestAlgorithm}</code></pre>
        </section>
        <p className="panel-note">
          The predictor learns from historical daily returns. The bundled dataset is from 2017, so predictions are experimental and not financial advice.
        </p>
      </Panel>
    </div>
  );
}

const QUANT_FINANCE_SOURCES = [
  { title: "Returns and volatility", path: "backend/services/market_math.py", code: marketMathSource },
  { title: "Portfolio value and profit/loss", path: "backend/services/portfolio_service.py", code: portfolioSource },
  { title: "Portfolio risk and concentration", path: "backend/services/risk_service.py", code: riskSource },
  { title: "Risk-adjusted stock ranking", path: "backend/services/recommendation_service.py", code: recommendationSource },
  { title: "Drawdown and correlation comparison", path: "backend/services/comparison_service.py", code: comparisonSource },
  { title: "What-if portfolio analysis", path: "backend/services/simulator_service.py", code: simulatorSource },
];

export function QuantFinanceCodeView() {
  return (
    <div className="panel-stack">
      <Panel
        title="Quantitative finance algorithms"
        tag="PYTHON SOURCE"
        sub="These are the portfolio and market calculations used by the backend, shown directly from their source files."
      >
        {QUANT_FINANCE_SOURCES.map((source) => (
          <section className="source-block" key={source.path}>
            <div className="source-head">
              <h3>{source.title}</h3>
              <code>{source.path}</code>
            </div>
            <pre className="source-code"><code>{source.code}</code></pre>
          </section>
        ))}
        <p className="panel-note">
          These calculations use the projectâ€™s historical 2017 price data. They describe past data and do not predict future returns.
        </p>
      </Panel>
    </div>
  );
}

export function RecommendationsView({ recommendations, focusSymbol }) {
  const [explanation, setExplanation] = useState(null);
  const [explaining, setExplaining] = useState("");
  const [error, setError] = useState("");

  const explain = async (symbol) => {
    setExplaining(symbol);
    setError("");
    try {
      setExplanation(await api.explain(symbol));
    } catch (err) {
      setError(err.message);
    } finally {
      setExplaining("");
    }
  };

  useEffect(() => {
    if (focusSymbol) explain(focusSymbol);
  }, [focusSymbol]);

  return (
    <div className="panel-stack">
      <Panel
        title="Smart recommendations"
        tag={recommendations ? recommendations.profile : ""}
        sub={
          recommendations
            ? `Ranked by 2017 return per unit of risk across ${recommendations.candidates_considered} eligible stocks. Sector exposure of 50%+ applies a 25% penalty.`
            : "Loading recommendations..."
        }
      >
        {recommendations && recommendations.recommendations.length > 0 ? (
          <div className="rec-grid rec-grid-wide">
            {recommendations.recommendations.map((item) => (
              <RecCard
                key={item.symbol}
                item={item}
                onExplain={explain}
                explaining={explaining}
              />
            ))}
          </div>
        ) : (
          <p className="empty">
            No picks match your current volatility cap. Try a different risk
            profile in My Profile.
          </p>
        )}

        {error && <p className="error">{error}</p>}

        {explanation && (
          <ExplainBlock
            explanation={explanation}
            onClose={() => setExplanation(null)}
          />
        )}
      </Panel>
    </div>
  );
}

function initialAllocations(portfolio) {
  const priced = (portfolio?.holdings || []).filter(
    (holding) => holding.priced && holding.market_value
  );
  if (priced.length > 0) {
    return priced.slice(0, 4).map((holding) => ({
      symbol: holding.symbol,
      amount: Math.round(holding.market_value),
    }));
  }
  return [
    { symbol: "AAPL", amount: 1000 },
    { symbol: "MSFT", amount: 1000 },
  ];
}

export function SimulatorView({ portfolio }) {
  const [rows, setRows] = useState(() => initialAllocations(portfolio));
  const [query, setQuery] = useState("");
  const [suggestions, setSuggestions] = useState([]);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    const term = query.trim();
    if (!term) {
      setSuggestions([]);
      return undefined;
    }
    let alive = true;
    const timer = setTimeout(async () => {
      try {
        const data = await api.searchStocks(term);
        if (alive) setSuggestions(data.results);
      } catch {
        if (alive) setSuggestions([]);
      }
    }, 180);
    return () => {
      alive = false;
      clearTimeout(timer);
    };
  }, [query]);

  const run = async (next = rows) => {
    const allocations = {};
    for (const row of next) {
      const amount = Number(row.amount);
      if (amount > 0) {
        allocations[row.symbol] = (allocations[row.symbol] || 0) + amount;
      }
    }
    if (Object.keys(allocations).length === 0) {
      setError("Add at least one allocation with an amount.");
      return;
    }
    setBusy(true);
    setError("");
    try {
      setResult(await api.whatIf(allocations));
    } catch (err) {
      setError(err.message);
      setResult(null);
    } finally {
      setBusy(false);
    }
  };

  useEffect(() => {
    run(rows);
  }, []);

  const updateAmount = (symbol, value) => {
    setRows((previous) =>
      previous.map((row) =>
        row.symbol === symbol ? { ...row, amount: value } : row
      )
    );
  };

  const addSymbol = (stock) => {
    if (rows.some((row) => row.symbol === stock.symbol)) {
      setQuery("");
      setSuggestions([]);
      return;
    }
    if (rows.length >= 6) {
      setError("Simulate up to six symbols at a time.");
      return;
    }
    setRows((previous) => [
      ...previous,
      { symbol: stock.symbol, amount: 1000 },
    ]);
    setQuery("");
    setSuggestions([]);
  };

  const removeRow = (symbol) => {
    if (rows.length <= 1) {
      setError("Keep at least one allocation.");
      return;
    }
    setRows((previous) => previous.filter((row) => row.symbol !== symbol));
  };

  const holdings = useMemo(
    () => (result ? result.holdings : []),
    [result]
  );

  return (
    <div className="panel-stack">
      <Panel
        title="What-if investment simulator"
        tag="Not saved"
        sub={
          <>
            Set hypothetical amounts and see the resulting{" "}
            <Term term="volatility">volatility</Term>,{" "}
            <Term term="hhi">HHI</Term> and sector mix before you commit.
          </>
        }
      >
        <div className="sim-add">
          <div className="field holding-search">
            <label className="field-label" htmlFor="simQuery">
              Add a stock to the simulation
            </label>
            <div className="input-line">
              <input
                id="simQuery"
                type="text"
                autoComplete="off"
                placeholder="Search AAPL or Apple"
                value={query}
                onChange={(event) => setQuery(event.target.value)}
              />
            </div>
            {suggestions.length > 0 && (
              <div className="suggestions">
                {suggestions.map((stock) => (
                  <button
                    key={stock.symbol}
                    type="button"
                    className="suggestion"
                    onClick={() => addSymbol(stock)}
                  >
                    <b>{stock.symbol}</b>
                    <span>{stock.company_name}</span>
                    <span className="suggestion-sector">{stock.sector}</span>
                  </button>
                ))}
              </div>
            )}
          </div>
        </div>

        <div className="sim-rows">
          {rows.map((row) => (
            <div className="sim-row" key={row.symbol}>
              <span className="row-symbol">{row.symbol}</span>
              <div className="input-line">
                <span className="prefix">$</span>
                <input
                  type="number"
                  min="0"
                  step="100"
                  value={row.amount}
                  onChange={(event) =>
                    updateAmount(row.symbol, event.target.value)
                  }
                  aria-label={`Amount for ${row.symbol}`}
                />
              </div>
              <button
                type="button"
                className="icon-btn"
                aria-label={`Remove ${row.symbol}`}
                onClick={() => removeRow(row.symbol)}
              >
                Ã—
              </button>
            </div>
          ))}
        </div>

        <div className="sim-actions">
          <button
            type="button"
            className="btn-lime btn-small"
            onClick={() => run(rows)}
            disabled={busy}
          >
            {busy ? "Simulating..." : "Run simulation"}
          </button>
          <span className="exp-hint">
            Uses 2017 daily returns Â· no rebalancing
          </span>
        </div>

        {error && <p className="error">{error}</p>}

        {result && (
          <>
            <div className="risk-stats">
              <div>
                <span className="risk-value">
                  {formatMarket(result.invested_total)}
                </span>
                <span className="risk-label">Simulated value</span>
              </div>
              <div>
                <span className="risk-value">
                  {formatPercent(result.portfolio_volatility, 1)}
                </span>
                <span className="risk-label">Portfolio volatility</span>
              </div>
              <div>
                <span className="risk-value">
                  {formatPercent(result.expected_annual_return_percent, 1)}
                </span>
                <span className="risk-label">Weighted annual return</span>
              </div>
              <div>
                <span className="risk-value">{result.hhi.toFixed(2)}</span>
                <span className="risk-label">HHI concentration</span>
              </div>
            </div>

            <div className="sim-deltas">
              <span className="panel-note">
                Current: {formatMarket(result.current.value)} Â·{" "}
                {formatPercent(result.current.portfolio_volatility, 1)} vol Â·{" "}
                {result.current.effective_positions.toFixed(1)} effective
                positions
              </span>
              <span
                className={
                  result.changes.volatility > 0
                    ? "down"
                    : result.changes.volatility < 0
                      ? "up"
                      : ""
                }
              >
                Volatility change:{" "}
                {formatSignedPercent(result.changes.volatility)}
              </span>
            </div>

            {result.warnings.length > 0 && (
              <ul className="warn-list">
                {result.warnings.map((warning) => (
                  <li key={warning}>{warning}</li>
                ))}
              </ul>
            )}

            <div className="sector-list">
              {result.sector_weights.map((sector) => (
                <div className="sector-row" key={sector.sector}>
                  <span className="sector-name">{sector.sector}</span>
                  <span className="bar-track">
                    <span
                      className={`bar-fill${
                        sector.weight_percent >= 50 ? " warn" : ""
                      }`}
                      style={{
                        width: `${Math.min(sector.weight_percent, 100)}%`,
                      }}
                    />
                  </span>
                  <span className="num">
                    {formatPercent(sector.weight_percent, 1)}
                  </span>
                </div>
              ))}
            </div>

            <div className="table-wrap">
              <table className="data-table">
                <thead>
                  <tr>
                    <th>Stock</th>
                    <th>Amount</th>
                    <th>Weight</th>
                    <th>Annualized return</th>
                    <th>Volatility</th>
                  </tr>
                </thead>
                <tbody>
                  {holdings.map((holding) => (
                    <tr key={holding.symbol}>
                      <td>
                        <span className="row-symbol">{holding.symbol}</span>
                        <span className="row-company">{holding.sector}</span>
                      </td>
                      <td className="num">{formatMarket(holding.amount)}</td>
                      <td className="num">
                        {formatPercent(holding.weight_percent, 1)}
                      </td>
                      <td className="num">
                        {formatPercent(
                          holding.annualized_return_percent,
                          1
                        )}
                      </td>
                      <td className="num">
                        {formatPercent(holding.volatility_percent, 1)}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            <p className="panel-note">{result.note}</p>
          </>
        )}
      </Panel>
    </div>
  );
}
```

---

## `src\components\workspace\Learning.jsx`

```jsx
import { useEffect, useMemo, useState } from "react";
import { Term } from "../../beginner.jsx";
import { api } from "../../api";
import { formatPercent } from "../../utils";
import { Panel } from "./parts.jsx";

export function LearningView({ topics, onRefresh, focus = "basics" }) {
  const [openId, setOpenId] = useState(null);
  const [detail, setDetail] = useState(null);
  const [answers, setAnswers] = useState({});
  const [result, setResult] = useState(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    if (!topics.length) return;
    if (focus === "basics") return;
    const target = topics.find((topic) => !topic.passed) || topics[0];
    if (target && openId !== target.id) {
      toggleTopic(target.id);
    }
  }, [focus, topics]);

  const questionById = useMemo(() => {
    if (!detail) return {};
    return Object.fromEntries(
      detail.questions.map((question) => [question.id, question])
    );
  }, [detail]);

  async function toggleTopic(topicId) {
    if (openId === topicId) {
      setOpenId(null);
      setDetail(null);
      setAnswers({});
      setResult(null);
      setError("");
      return;
    }

    setOpenId(topicId);
    setDetail(null);
    setAnswers({});
    setResult(null);
    setError("");
    try {
      setDetail(await api.topic(topicId));
    } catch (err) {
      setError(err.message);
    }
  }

  const selectOption = (questionId, index) => {
    if (result) return;
    setAnswers((previous) => ({ ...previous, [questionId]: index }));
    setError("");
  };

  const submitQuiz = async () => {
    if (!detail || busy) return;
    if (detail.questions.some((question) => answers[question.id] === undefined)) {
      setError("Answer every question before submitting.");
      return;
    }

    setBusy(true);
    setError("");
    try {
      setResult(await api.submitQuiz(detail.id, answers));
      onRefresh();
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  };

  const resetQuiz = () => {
    setAnswers({});
    setResult(null);
    setError("");
  };

  const passed = topics.filter((topic) => topic.passed).length;

  return (
    <Panel
      title="Learning centre"
      tag={`${passed}/${topics.length} passed`}
      sub={
        <>
          Short lessons with graded quizzes. Best scores are kept, and passing a
          quiz marks the topic complete. Hover dotted{" "}
          <Term term="volatility">terms</Term> in beginner mode for a plain
          definition.
        </>
      }
    >
      <div className="learning-list">
        {topics.map((topic) => (
          <div className="learning-item" key={topic.id}>
            <button
              type="button"
              className={`learning-row${openId === topic.id ? " active" : ""}`}
              aria-expanded={openId === topic.id}
              onClick={() => toggleTopic(topic.id)}
            >
              <span className="learning-main">
                <span className="learning-title">{topic.title}</span>
                <span className="learning-sub">{topic.summary}</span>
              </span>
              <span className="learning-side">
                {topic.passed ? (
                  <span className="badge">Passed</span>
                ) : topic.best_score !== null ? (
                  <span className="learning-score">
                    {formatPercent(topic.best_score, 0)}
                  </span>
                ) : (
                  <span className="learning-score">New</span>
                )}
                <span
                  className={`chevron${openId === topic.id ? " open" : ""}`}
                  aria-hidden="true"
                >
                  âŒ„
                </span>
              </span>
            </button>

            {openId === topic.id && detail && (
              <div className="lesson">
                {detail.lesson.map((paragraph, index) => (
                  <p key={index}>{paragraph}</p>
                ))}

                <div className="quiz">
                  {detail.questions.map((question, questionIndex) => (
                    <div className="quiz-question" key={question.id}>
                      <p className="quiz-prompt">
                        <span className="quiz-index">
                          {String(questionIndex + 1).padStart(2, "0")}
                        </span>
                        {question.prompt}
                      </p>
                      <div
                        className="option-list"
                        role="radiogroup"
                        aria-label={question.prompt}
                      >
                        {question.options.map((option, optionIndex) => {
                          const isSelected =
                            answers[question.id] === optionIndex;
                          return (
                            <button
                              type="button"
                              role="radio"
                              aria-checked={isSelected}
                              key={option}
                              className={`option${isSelected ? " selected" : ""}`}
                              onClick={() =>
                                selectOption(question.id, optionIndex)
                              }
                            >
                              <span className="option-mark">
                                {String.fromCharCode(65 + optionIndex)}
                              </span>
                              {option}
                            </button>
                          );
                        })}
                      </div>
                    </div>
                  ))}

                  {error && (
                    <p className="error" role="alert">
                      {error}
                    </p>
                  )}

                  {result ? (
                    <div className="quiz-result">
                      <div className="quiz-result-head">
                        <span
                          className={`quiz-score ${
                            result.passed ? "pass" : "fail"
                          }`}
                        >
                          {formatPercent(result.score, 0)}
                        </span>
                        <span className="quiz-verdict">
                          {result.passed ? "Passed" : "Keep practising"} Â·{" "}
                          {result.correct_count}/{result.total} correct Â· best{" "}
                          {formatPercent(result.best_score, 0)}
                        </span>
                      </div>

                      <ul className="feedback-list">
                        {result.feedback.map((item) => {
                          const question = questionById[item.question_id];
                          return (
                            <li
                              className={`feedback${
                                item.correct ? " correct" : " incorrect"
                              }`}
                              key={item.question_id}
                            >
                              <span className="feedback-mark">
                                {item.correct ? "âœ“" : "Ã—"}
                              </span>
                              <span>
                                <b>
                                  {item.correct
                                    ? "Correct"
                                    : `Answer: ${
                                        question.options[item.correct_option]
                                      }`}
                                </b>
                                <span className="feedback-text">
                                  {item.explanation}
                                </span>
                              </span>
                            </li>
                          );
                        })}
                      </ul>

                      <button
                        type="button"
                        className="btn-ghost btn-small"
                        onClick={resetQuiz}
                      >
                        Try again
                      </button>
                    </div>
                  ) : (
                    <div className="quiz-actions">
                      <span className="exp-hint">
                        {Object.keys(answers).length}/{detail.questions.length}{" "}
                        answered
                      </span>
                      <button
                        type="button"
                        className="btn-lime btn-small"
                        onClick={submitQuiz}
                        disabled={busy}
                      >
                        {busy ? "Grading..." : "Submit answers"}
                      </button>
                    </div>
                  )}
                </div>
              </div>
            )}

            {openId === topic.id && !detail && !error && (
              <p className="empty">Loading lesson...</p>
            )}
          </div>
        ))}
      </div>
    </Panel>
  );
}

export function ProgressView() {
  const [progress, setProgress] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    let alive = true;
    api
      .progress()
      .then((data) => {
        if (alive) setProgress(data);
      })
      .catch((err) => {
        if (alive) setError(err.message);
      });
    return () => {
      alive = false;
    };
  }, []);

  if (error) return <p className="error">{error}</p>;
  if (!progress) return <p className="dash-loading">Loading progress...</p>;

  return (
    <div className="panel-stack">
      <Panel
        title="Learning progress"
        tag={`${progress.completed_topics}/${progress.total_topics} complete`}
        sub="Passing a quiz (60% or higher) marks a topic complete. Your best score is kept across retries."
      >
        <dl className="mini-stats">
          <div>
            <dt>Completed topics</dt>
            <dd>
              {progress.completed_topics} / {progress.total_topics}
            </dd>
          </div>
          <div>
            <dt>Average best score</dt>
            <dd>{formatPercent(progress.average_best_score, 0)}</dd>
          </div>
          <div>
            <dt>Completion</dt>
            <dd>
              {formatPercent(
                progress.total_topics
                  ? (progress.completed_topics / progress.total_topics) * 100
                  : 0,
                0
              )}
            </dd>
          </div>
        </dl>

        <div className="table-wrap">
          <table className="data-table">
            <thead>
              <tr>
                <th>Topic</th>
                <th>Level</th>
                <th>Best score</th>
                <th>Status</th>
                <th>Completed</th>
              </tr>
            </thead>
            <tbody>
              {progress.topics.map((topic) => (
                <tr key={topic.id}>
                  <td>
                    <span className="row-symbol">{topic.title}</span>
                    <span className="row-company">{topic.summary}</span>
                  </td>
                  <td className="num">{topic.level}</td>
                  <td className="num">
                    {topic.best_score === null
                      ? "â€”"
                      : formatPercent(topic.best_score, 0)}
                  </td>
                  <td className="num">
                    {topic.passed ? (
                      <span className="badge">Passed</span>
                    ) : (
                      "In progress"
                    )}
                  </td>
                  <td className="num">
                    {topic.completed_at
                      ? new Date(topic.completed_at).toLocaleDateString()
                      : "â€”"}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </Panel>
    </div>
  );
}
```

---

## `src\components\workspace\Market.jsx`

```jsx
import { useEffect, useMemo, useState } from "react";
import { Term } from "../../beginner.jsx";
import { api } from "../../api";
import {
  formatMarket,
  formatPercent,
  formatSignedPercent,
} from "../../utils";
import { Panel, Sparkline } from "./parts.jsx";

function useSuggestions(query, enabled = true) {
  const [suggestions, setSuggestions] = useState([]);

  useEffect(() => {
    const term = query.trim();
    if (!term || !enabled) {
      setSuggestions([]);
      return undefined;
    }

    let alive = true;
    const timer = setTimeout(async () => {
      try {
        const data = await api.searchStocks(term);
        if (alive) setSuggestions(data.results);
      } catch {
        if (alive) setSuggestions([]);
      }
    }, 180);

    return () => {
      alive = false;
      clearTimeout(timer);
    };
  }, [query, enabled]);

  return [suggestions, setSuggestions];
}

function SearchField({ id, label, value, onChange, suggestions, onSelect }) {
  return (
    <div className="field holding-search">
      <label className="field-label" htmlFor={id}>
        {label}
      </label>
      <div className="input-line">
        <input
          id={id}
          type="text"
          autoComplete="off"
          placeholder="Search AAPL or Apple"
          value={value}
          onChange={(event) => onChange(event.target.value)}
        />
      </div>
      {suggestions.length > 0 && (
        <div className="suggestions">
          {suggestions.map((stock) => (
            <button
              key={stock.symbol}
              type="button"
              className="suggestion"
              onClick={() => onSelect(stock)}
            >
              <b>{stock.symbol}</b>
              <span>{stock.company_name}</span>
              <span className="suggestion-sector">{stock.sector}</span>
            </button>
          ))}
        </div>
      )}
    </div>
  );
}

function useHistory(symbol) {
  const [history, setHistory] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    if (!symbol) return undefined;
    let alive = true;
    setHistory(null);
    setError("");
    api
      .stockHistory(symbol)
      .then((data) => {
        if (alive) setHistory(data);
      })
      .catch((err) => {
        if (alive) setError(err.message);
      });
    return () => {
      alive = false;
    };
  }, [symbol]);

  return { history, error };
}

export function ExplorerView({ refreshToken }) {
  const [query, setQuery] = useState("");
  const [suggestions, setSuggestions] = useSuggestions(query);
  const [selected, setSelected] = useState(null);
  const [detail, setDetail] = useState(null);
  const [error, setError] = useState("");
  const [stocks, setStocks] = useState([]);
  const [watchBusy, setWatchBusy] = useState(false);
  const [watchNote, setWatchNote] = useState("");
  const { history } = useHistory(selected?.symbol);

  useEffect(() => {
    api
      .stocks()
      .then((data) => setStocks(data.stocks))
      .catch(() => {});
  }, [refreshToken]);

  useEffect(() => {
    if (!selected) {
      setDetail(null);
      return undefined;
    }
    let alive = true;
    setError("");
    api
      .stockDetail(selected.symbol)
      .then((data) => {
        if (alive) setDetail(data);
      })
      .catch((err) => {
        if (alive) setError(err.message);
      });
    return () => {
      alive = false;
    };
  }, [selected]);

  const choose = (stock) => {
    setSelected(stock);
    setQuery(`${stock.symbol} â€” ${stock.company_name}`);
    setSuggestions([]);
    setWatchNote("");
  };

  const addWatch = async () => {
    if (!selected) return;
    setWatchBusy(true);
    setWatchNote("");
    try {
      const data = await api.addWatch(selected.symbol);
      setWatchNote(
        data.added
          ? `${selected.symbol} added to your watchlist.`
          : `${selected.symbol} is already on your watchlist.`
      );
    } catch (err) {
      setWatchNote(err.message);
    } finally {
      setWatchBusy(false);
    }
  };

  const points = useMemo(
    () => (history ? history.history.map((row) => row.close) : []),
    [history]
  );

  return (
    <div className="panel-stack">
      <Panel
        title="Stock explorer"
        sub="Every company in the imported 2017 dataset. Pick one to see its latest close and history."
      >
        <SearchField
          id="exploreQuery"
          label="Search the dataset"
          value={query}
          onChange={(value) => {
            setQuery(value);
            setSelected(null);
          }}
          suggestions={suggestions}
          onSelect={choose}
        />

        {!selected && (
          <div className="chip-cloud">
            {stocks.map((stock) => (
              <button
                key={stock.symbol}
                type="button"
                className="stock-chip"
                onClick={() => choose(stock)}
              >
                {stock.symbol}
              </button>
            ))}
          </div>
        )}

        {error && <p className="error">{error}</p>}

        {selected && (
          <div className="explorer-card">
            <div className="explorer-head">
              <div>
                <span className="explorer-symbol">{selected.symbol}</span>
                <p className="explorer-company">{selected.company_name}</p>
                <span className="panel-note">{selected.sector}</span>
              </div>
              <div className="explorer-price">
                <span className="explorer-close">
                  {detail?.latest_price
                    ? formatMarket(detail.latest_price.close)
                    : "â€”"}
                </span>
                <span className="panel-note">
                  as of {detail?.latest_price?.date || "â€”"}
                </span>
              </div>
            </div>

            <div className="explorer-chart">
              <Sparkline points={points} width={320} height={72} />
            </div>

            <dl className="mini-stats">
              <div>
                <dt>History rows</dt>
                <dd>{detail?.history_rows ?? "â€”"}</dd>
              </div>
              <div>
                <dt>Volume (last)</dt>
                <dd>
                  {detail?.latest_price
                    ? new Intl.NumberFormat("en-US", {
                        notation: "compact",
                      }).format(detail.latest_price.volume)
                    : "â€”"}
                </dd>
              </div>
              <div>
                <dt>Period return</dt>
                <dd>
                  {points.length > 1
                    ? formatSignedPercent(
                        (points[points.length - 1] / points[0] - 1) * 100
                      )
                    : "â€”"}
                </dd>
              </div>
            </dl>

            <div className="explorer-actions">
              <button
                type="button"
                className="btn-lime btn-small"
                onClick={addWatch}
                disabled={watchBusy}
              >
                {watchBusy ? "Adding..." : "Add to watchlist"}
              </button>
              {watchNote && <span className="notice">{watchNote}</span>}
            </div>
          </div>
        )}
      </Panel>
    </div>
  );
}

export function HistoryView({ focusSymbol }) {
  const [query, setQuery] = useState("");
  const [suggestions, setSuggestions] = useSuggestions(query);
  const [symbol, setSymbol] = useState(focusSymbol || "AAPL");
  const { history, error } = useHistory(symbol);
  const rows = history?.history || [];
  const points = rows.map((row) => row.close);

  const periodReturn =
    rows.length > 1 ? (rows[rows.length - 1].close / rows[0].close - 1) * 100 : null;
  const dailyReturns = rows.slice(1).map((row, index) => {
    const previous = rows[index].close;
    return (row.close / previous - 1) * 100;
  });

  return (
    <Panel
      title="Historical analysis"
      tag={history ? `${history.count} sessions` : ""}
      sub="Daily closes from 2017. Returns shown here are historical, not a forecast."
    >
      <div className="history-picker">
        <SearchField
          id="historyQuery"
          label="Choose a stock"
          value={query}
          onChange={(value) => {
            setQuery(value);
          }}
          suggestions={suggestions}
          onSelect={(stock) => {
            setSymbol(stock.symbol);
            setQuery("");
            setSuggestions([]);
          }}
        />
        <span className="mono-tag">{symbol}</span>
      </div>

      {error && <p className="error">{error}</p>}

      {rows.length > 0 && (
        <>
          <div className="history-head">
            <div>
              <span className="explorer-symbol">{history.company_name}</span>
              <p className="panel-note">
                {rows[0].date} â†’ {rows[rows.length - 1].date}
              </p>
            </div>
            <div className="history-figures">
              <span>{formatMarket(rows[rows.length - 1].close)}</span>
              <span
                className={
                  periodReturn > 0 ? "up" : periodReturn < 0 ? "down" : ""
                }
              >
                {formatSignedPercent(periodReturn)}
              </span>
            </div>
          </div>

          <div className="explorer-chart history-chart">
            <Sparkline points={points} width={640} height={120} />
          </div>

          <dl className="mini-stats">
            <div>
              <dt>First close</dt>
              <dd>{formatMarket(rows[0].close)}</dd>
            </div>
            <div>
              <dt>Latest close</dt>
              <dd>{formatMarket(rows[rows.length - 1].close)}</dd>
            </div>
            <div>
              <dt>Best day</dt>
              <dd className="up">
                {formatSignedPercent(Math.max(...dailyReturns))}
              </dd>
            </div>
            <div>
              <dt>Worst day</dt>
              <dd className="down">
                {formatSignedPercent(Math.min(...dailyReturns))}
              </dd>
            </div>
          </dl>

          <div className="table-wrap">
            <table className="data-table">
              <thead>
                <tr>
                  <th>Date</th>
                  <th>Close</th>
                  <th>Volume</th>
                </tr>
              </thead>
              <tbody>
                {rows
                  .slice()
                  .reverse()
                  .slice(0, 10)
                  .map((row) => (
                    <tr key={row.date}>
                      <td className="num">{row.date}</td>
                      <td className="num">{formatMarket(row.close)}</td>
                      <td className="num">
                        {new Intl.NumberFormat("en-US", {
                          notation: "compact",
                        }).format(row.volume)}
                      </td>
                    </tr>
                  ))}
              </tbody>
            </table>
          </div>
        </>
      )}
    </Panel>
  );
}

export function CompareView() {
  const [symbols, setSymbols] = useState(["AAPL", "MSFT"]);
  const [query, setQuery] = useState("");
  const [suggestions, setSuggestions] = useSuggestions(query);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const run = async (next = symbols) => {
    if (next.length < 2) {
      setError("Pick at least two stocks.");
      return;
    }
    setLoading(true);
    setError("");
    try {
      setResult(await api.compare(next));
    } catch (err) {
      setError(err.message);
      setResult(null);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    run(["AAPL", "MSFT"]);
  }, []);

  const addSymbol = (stock) => {
    if (symbols.includes(stock.symbol)) {
      setQuery("");
      setSuggestions([]);
      return;
    }
    if (symbols.length >= 5) {
      setError("Compare up to five stocks at a time.");
      return;
    }
    const next = [...symbols, stock.symbol];
    setSymbols(next);
    setQuery("");
    setSuggestions([]);
    run(next);
  };

  const removeSymbol = (symbol) => {
    if (symbols.length <= 2) {
      setError("Keep at least two stocks in the comparison.");
      return;
    }
    const next = symbols.filter((item) => item !== symbol);
    setSymbols(next);
    run(next);
  };

  const corrTone = (value) => {
    if (value === null || value === undefined) return "";
    if (value >= 0.7) return "corr-high";
    if (value <= 0.2) return "corr-low";
    return "corr-mid";
  };

  return (
    <Panel
      title="Stock comparison lab"
      tag={`${symbols.length} selected`}
      sub={
        <>
          Compare return, <Term term="volatility">volatility</Term>,{" "}
          <Term term="drawdown">max drawdown</Term> and{" "}
          <Term term="correlation">correlation</Term> over the same 2017 window.
        </>
      }
    >
      <div className="compare-controls">
        <SearchField
          id="compareQuery"
          label="Add a stock"
          value={query}
          onChange={setQuery}
          suggestions={suggestions}
          onSelect={addSymbol}
        />
        <div className="compare-chips">
          {symbols.map((symbol) => (
            <span className="compare-chip" key={symbol}>
              {symbol}
              <button
                type="button"
                aria-label={`Remove ${symbol}`}
                onClick={() => removeSymbol(symbol)}
              >
                Ã—
              </button>
            </span>
          ))}
        </div>
      </div>

      {error && <p className="error">{error}</p>}
      {loading && <p className="dash-loading">Comparing...</p>}

      {result && (
        <>
          <div className="table-wrap">
            <table className="data-table compare-table">
              <thead>
                <tr>
                  <th>Stock</th>
                  <th>Period return</th>
                  <th>Annualized return</th>
                  <th>Volatility</th>
                  <th>Ratio</th>
                  <th>Max drawdown</th>
                  <th>Best / worst day</th>
                </tr>
              </thead>
              <tbody>
                {result.metrics.map((item) => (
                  <tr key={item.symbol}>
                    <td>
                      <span className="row-symbol">{item.symbol}</span>
                      <span className="row-company">{item.company_name}</span>
                    </td>
                    <td
                      className={`num ${
                        item.period_return_percent > 0 ? "up" : "down"
                      }`}
                    >
                      {formatPercent(item.period_return_percent, 2)}
                    </td>
                    <td className="num">
                      {formatPercent(item.annualized_return_percent, 1)}
                    </td>
                    <td className="num">
                      {formatPercent(item.volatility_percent, 1)}
                    </td>
                    <td className="num">
                      {item.risk_adjusted_ratio?.toFixed(2) ?? "â€”"}
                    </td>
                    <td className="num down">
                      {formatPercent(item.max_drawdown_percent, 1)}
                    </td>
                    <td className="num">
                      <span className="up">
                        {formatPercent(item.best_day_percent, 1)}
                      </span>{" "}
                      /{" "}
                      <span className="down">
                        {formatPercent(item.worst_day_percent, 1)}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          {result.correlation.matrix && (
            <div className="corr-block">
              <h3 className="block-title">
                <Term term="correlation">Correlation matrix</Term>
              </h3>
              <table className="corr-table">
                <thead>
                  <tr>
                    <th />
                    {result.correlation.symbols.map((symbol) => (
                      <th key={symbol}>{symbol}</th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {result.correlation.matrix.map((row, rowIndex) => (
                    <tr key={result.correlation.symbols[rowIndex]}>
                      <th>{result.correlation.symbols[rowIndex]}</th>
                      {row.map((value, columnIndex) => (
                        <td
                          key={`${rowIndex}-${columnIndex}`}
                          className={corrTone(value)}
                        >
                          {value === null ? "â€”" : value.toFixed(2)}
                        </td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
              <p className="panel-note">
                {result.aligned_days} overlapping trading days. Values near 1
                move together; near 0 diverge.
              </p>
            </div>
          )}
        </>
      )}
    </Panel>
  );
}
```

---

## `src\components\workspace\Overview.jsx`

```jsx
import { Term } from "../../beginner.jsx";
import {
  formatMarket,
  formatPercent,
  formatSignedPercent,
} from "../../utils";
import { HealthCard, Panel, RecCard } from "./parts.jsx";

const TONE = (value) => {
  const amount = Number(value);
  if (!Number.isFinite(amount) || amount === 0) return "";
  return amount > 0 ? "up" : "down";
};

export default function Overview({ user, data, onNavigate }) {
  const { portfolio, risk, recommendations, health, topics } = data;
  const firstName = (user?.name || "investor").split(" ")[0];
  const completed = topics.filter((topic) => topic.passed).length;

  return (
    <div className="panel-stack">
      <div className="overview-hero">
        <div>
          <p className="kicker">
            <span className="kicker-index">01</span>
            Dashboard
          </p>
          <h2 className="display display-sm">
            Welcome back, <em>{firstName}</em>.
          </h2>
          <p className="hero-copy">
            One workspace for holdings, watchlist, risk and lessons â€” computed
            from the imported 2017 market dataset.
          </p>
        </div>
        <div className="overview-actions">
          <button
            type="button"
            className="btn-ghost btn-small"
            onClick={() => onNavigate("simulator")}
          >
            Run a what-if
          </button>
          <button
            type="button"
            className="btn-lime btn-small"
            onClick={() => onNavigate("portfolio")}
          >
            Manage holdings
          </button>
        </div>
      </div>

      {portfolio && (
        <dl className="metric-row dashboard-metrics">
          <div className="metric">
            <dt>
              Portfolio <Term term="market value">value</Term>
            </dt>
            <dd>{formatMarket(portfolio.total_value)}</dd>
          </div>
          <div className="metric">
            <dt>
              <Term term="unrealized p/l">Unrealized P/L</Term>
            </dt>
            <dd className={TONE(portfolio.total_pl)}>
              {formatMarket(portfolio.total_pl)}
              <span className="metric-sub">
                {formatSignedPercent(portfolio.total_pl_percent)}
              </span>
            </dd>
          </div>
          <div className="metric">
            <dt>Health score</dt>
            <dd>
              {health ? (
                <>
                  {health.score.toFixed(0)}
                  <span className="metric-sub">{health.grade}</span>
                </>
              ) : (
                "â€”"
              )}
            </dd>
          </div>
          <div className="metric">
            <dt>Risk level</dt>
            <dd className={`risk-text-${risk?.risk_level || "none"}`}>
              {risk ? risk.risk_level : "â€”"}
            </dd>
          </div>
        </dl>
      )}

      <div className="overview-grid">
        <Panel
          title="Portfolio health"
          tag={health ? `Grade ${health.grade}` : ""}
          sub={
            <>
              A weighted blend of diversification, concentration, sector balance
              and <Term term="volatility">volatility</Term>.
            </>
          }
        >
          <HealthCard health={health} compact />
          <button
            type="button"
            className="btn-ghost btn-small"
            onClick={() => onNavigate("diversification")}
          >
            Open diversification report
          </button>
        </Panel>

        <Panel
          title="Risk alerts"
          tag={risk ? `${risk.alerts.length} active` : ""}
          sub="Concentration, position size and sector exposure checks."
        >
          {risk && risk.alerts.length > 0 ? (
            <ul className="alert-list">
              {risk.alerts.slice(0, 4).map((alert) => (
                <li
                  className={`alert alert-${alert.severity}`}
                  key={`${alert.alert_type}-${alert.message}`}
                >
                  <span className="alert-type">
                    {alert.alert_type.replaceAll("_", " ")}
                  </span>
                  <span>{alert.message}</span>
                </li>
              ))}
            </ul>
          ) : (
            <p className="empty">
              No risk alerts yet. Add holdings to run the checks.
            </p>
          )}
          <button
            type="button"
            className="btn-ghost btn-small"
            onClick={() => onNavigate("alerts")}
          >
            View full risk report
          </button>
        </Panel>
      </div>

      <Panel
        title="Recommended next"
        tag={recommendations ? recommendations.profile : ""}
        sub={
          recommendations
            ? `Ranked by return per unit of risk across ${recommendations.candidates_considered} eligible stocks.`
            : "Loading recommendations..."
        }
      >
        {recommendations && recommendations.recommendations.length > 0 ? (
          <div className="rec-grid rec-grid-wide">
            {recommendations.recommendations.slice(0, 3).map((item) => (
              <RecCard
                key={item.symbol}
                item={item}
                onExplain={(symbol) => onNavigate("recommendations", symbol)}
                explaining={null}
              />
            ))}
          </div>
        ) : (
          <p className="empty">No picks match your current volatility cap.</p>
        )}
      </Panel>

      <div className="jump-grid">
        <button
          type="button"
          className="jump-card"
          onClick={() => onNavigate("watchlist")}
        >
          <span className="jump-kicker">Smart watchlist</span>
          <span className="jump-title">Track stocks you do not own yet.</span>
          <span className="jump-meta">Change since you added them â†’</span>
        </button>
        <button
          type="button"
          className="jump-card"
          onClick={() => onNavigate("compare")}
        >
          <span className="jump-kicker">Comparison lab</span>
          <span className="jump-title">Put two or more stocks side by side.</span>
          <span className="jump-meta">Volatility, drawdown, correlation â†’</span>
        </button>
        <button
          type="button"
          className="jump-card"
          onClick={() => onNavigate("simulator")}
        >
          <span className="jump-kicker">What-if simulator</span>
          <span className="jump-title">Test an allocation before committing.</span>
          <span className="jump-meta">Hypothetical risk and HHI â†’</span>
        </button>
        <button
          type="button"
          className="jump-card"
          onClick={() => onNavigate("lessons")}
        >
          <span className="jump-kicker">Learning centre</span>
          <span className="jump-title">
            {completed} of {topics.length} topics passed.
          </span>
          <span className="jump-meta">
            {formatPercent(
              topics.length ? (completed / topics.length) * 100 : 0,
              0
            )}{" "}
            complete â†’
          </span>
        </button>
      </div>
    </div>
  );
}
```

---

## `src\components\workspace\parts.jsx`

```jsx
import { useEffect, useState } from "react";
import { Term } from "../../beginner.jsx";
import { api } from "../../api";
import {
  formatMarket,
  formatPercent,
  formatSignedPercent,
} from "../../utils";

export function Panel({ title, tag, sub, children, className = "" }) {
  return (
    <section className={`panel ${className}`.trim()}>
      <div className="panel-head">
        <h2>{title}</h2>
        {tag ? <span className="mono-tag">{tag}</span> : null}
      </div>
      {sub ? <p className="panel-sub">{sub}</p> : null}
      {children}
    </section>
  );
}

export function Sparkline({ points, width = 160, height = 42 }) {
  if (!points || points.length < 2) {
    return <span className="spark-empty">â€”</span>;
  }

  const min = Math.min(...points);
  const max = Math.max(...points);
  const span = max - min || 1;
  const step = 100 / (points.length - 1);
  const path = points
    .map((value, index) => {
      const x = (index * step).toFixed(2);
      const y = (30 - ((value - min) / span) * 26).toFixed(2);
      return `${index === 0 ? "M" : "L"}${x} ${y}`;
    })
    .join(" ");

  const rising = points[points.length - 1] >= points[0];

  return (
    <svg
      className={`sparkline ${rising ? "up" : "down"}`}
      viewBox="0 0 100 34"
      width={width}
      height={height}
      preserveAspectRatio="none"
      role="img"
      aria-label={rising ? "Price trend up" : "Price trend down"}
    >
      <path d={path} fill="none" stroke="currentColor" strokeWidth="1.4" />
    </svg>
  );
}

export function HealthCard({ health, compact = false }) {
  if (!health) {
    return <p className="dash-loading">Calculating health score...</p>;
  }

  return (
    <div className={`health${compact ? " health-compact" : ""}`}>
      <div className="health-top">
        <div
          className="health-ring"
          style={{ "--score": health.score }}
          aria-hidden="true"
        >
          <span>{health.score.toFixed(0)}</span>
        </div>
        <div className="health-copy">
          <span className="health-grade">Grade {health.grade}</span>
          <p>{health.summary}</p>
          <span className="panel-note">
            {health.priced_count} priced position
            {health.priced_count === 1 ? "" : "s"} Â· data {health.as_of}
          </span>
        </div>
      </div>

      <div className="health-components">
        {health.components.map((component) => (
          <div className="health-row" key={component.key}>
            <span className="health-label">{component.label}</span>
            <span className="bar-track">
              <span
                className={`bar-fill${component.score < 50 ? " warn" : ""}`}
                style={{ width: `${component.score}%` }}
              />
            </span>
            <span className="num">{component.score.toFixed(0)}</span>
            <span className="health-detail">{component.detail}</span>
          </div>
        ))}
      </div>

      {health.tips.length > 0 && (
        <ul className="tip-list">
          {health.tips.map((tip) => (
            <li key={tip}>{tip}</li>
          ))}
        </ul>
      )}
    </div>
  );
}

export function RecCard({ item, onExplain, explaining }) {
  return (
    <article className="rec-card">
      <div className="rec-top">
        <span className="rec-symbol">{item.symbol}</span>
        <span className="rec-score">{item.score.toFixed(2)}</span>
      </div>
      <p className="rec-meta">
        {item.sector} Â· ratio {item.risk_adjusted_ratio.toFixed(2)}
      </p>
      <p className="rec-stats">
        <span>
          {formatPercent(item.annualized_return_percent, 1)}{" "}
          <Term term="annualized return">return</Term>
        </span>
        <span>
          {formatPercent(item.volatility_percent, 1)}{" "}
          <Term term="volatility">vol</Term>
        </span>
        {item.already_held && <span className="chip">Held</span>}
        {item.penalty_applied && <span className="chip chip-warn">Penalty</span>}
      </p>
      <p className="rec-rationale">{item.rationale}</p>
      <NewsSentiment symbol={item.symbol} />
      {onExplain && (
        <button
          type="button"
          className="btn-ghost btn-small rec-action"
          onClick={() => onExplain(item.symbol)}
          disabled={explaining === item.symbol}
        >
          {explaining === item.symbol ? "Explaining..." : "Explain this score"}
        </button>
      )}
    </article>
  );
}

function sentimentChipClass(label) {
  if (label === "bullish") return "chip";
  if (label === "bearish") return "chip chip-warn";
  return "chip";
}

export function NewsSentiment({ symbol }) {
  const [open, setOpen] = useState(false);
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    if (!open || data || !symbol) return undefined;
    let alive = true;
    setLoading(true);
    setError("");
    api
      .nlpNews(symbol)
      .then((result) => {
        if (alive) setData(result);
      })
      .catch((err) => {
        if (alive) setError(err.message);
      })
      .finally(() => {
        if (alive) setLoading(false);
      });
    return () => {
      alive = false;
    };
  }, [open, data, symbol]);

  return (
    <div className="news-sentiment">
      <button
        type="button"
        className="btn-ghost btn-small rec-action"
        aria-expanded={open}
        onClick={() => setOpen((value) => !value)}
      >
        {open ? "Hide" : "Show"} NEWS &amp; SENTIMENT
      </button>
      {open && (
        <div className="news-sentiment-body">
          {loading && <p className="panel-note">Loading sentiment...</p>}
          {error && <p className="error">{error}</p>}
          {data && (
            <>
              <p className="rec-stats">
                <span className={sentimentChipClass(data.sentiment.label)}>
                  {data.sentiment.label}
                </span>
                <span className="panel-note">
                  score {data.sentiment.score.toFixed(2)} Â· sample mock headlines
                </span>
              </p>
              {data.keywords.length > 0 && (
                <p className="rec-meta">
                  Keywords:{" "}
                  {data.keywords.map((kw) => kw.keyword).join(", ")}
                </p>
              )}
              <ul className="news-list">
                {data.headlines.map((headline, index) => (
                  <li key={index}>
                    <span
                      className={sentimentChipClass(headline.sentiment)}
                    >
                      {headline.sentiment}
                    </span>{" "}
                    {headline.text}
                  </li>
                ))}
              </ul>
              {data.note && <p className="panel-note">{data.note}</p>}
            </>
          )}
        </div>
      )}
    </div>
  );
}

export function HoldingRows({ holdings }) {
  return holdings.map((holding) => (
    <tr key={holding.symbol}>
      <td>
        <span className="row-symbol">{holding.symbol}</span>
        <span className="row-company">{holding.company_name}</span>
      </td>
      <td className="num">
        {new Intl.NumberFormat("en-US", { maximumFractionDigits: 4 }).format(
          holding.quantity
        )}
      </td>
      <td className="num">{formatMarket(holding.purchase_price)}</td>
      <td className="num">
        {holding.priced ? formatMarket(holding.latest_close) : "â€”"}
      </td>
      <td className="num">
        {holding.priced ? formatMarket(holding.market_value) : "â€”"}
      </td>
      <td
        className={`num ${
          holding.unrealized_pl > 0
            ? "up"
            : holding.unrealized_pl < 0
              ? "down"
              : ""
        }`}
      >
        {holding.priced ? formatMarket(holding.unrealized_pl) : "â€”"}
        {holding.priced && (
          <span className="cell-sub">
            {formatSignedPercent(holding.return_percent)}
          </span>
        )}
      </td>
      <td className="num">{formatPercent(holding.allocation_percent, 1)}</td>
    </tr>
  ));
}
```

---

## `src\components\workspace\Portfolio.jsx`

```jsx
import { useEffect, useState } from "react";
import { Term } from "../../beginner.jsx";
import { api } from "../../api";
import {
  formatMarket,
  formatPercent,
  formatQuantity,
  formatSignedPercent,
} from "../../utils";
import { Panel } from "./parts.jsx";

function tone(value) {
  const amount = Number(value);
  if (!Number.isFinite(amount) || amount === 0) return "";
  return amount > 0 ? "up" : "down";
}

export default function Portfolio({ portfolio, refresh, refreshToken }) {
  const [query, setQuery] = useState("");
  const [suggestions, setSuggestions] = useState([]);
  const [selected, setSelected] = useState(null);
  const [quantity, setQuantity] = useState("");
  const [price, setPrice] = useState("");
  const [purchaseDate, setPurchaseDate] = useState("2017-06-01");
  const [note, setNote] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [flash, setFlash] = useState("");
  const [removing, setRemoving] = useState("");

  const [journal, setJournal] = useState([]);
  const [journalError, setJournalError] = useState("");

  useEffect(() => {
    const term = query.trim();
    if (!term || selected) {
      setSuggestions([]);
      return undefined;
    }

    let alive = true;
    const timer = setTimeout(async () => {
      try {
        const data = await api.searchStocks(term);
        if (alive) setSuggestions(data.results);
      } catch {
        if (alive) setSuggestions([]);
      }
    }, 180);

    return () => {
      alive = false;
      clearTimeout(timer);
    };
  }, [query, selected]);

  useEffect(() => {
    let alive = true;
    api
      .journal()
      .then((data) => {
        if (alive) {
          setJournal(data.entries);
          setJournalError("");
        }
      })
      .catch((err) => {
        if (alive) setJournalError(err.message);
      });
    return () => {
      alive = false;
    };
  }, [refreshToken]);

  const chooseStock = (stock) => {
    setSelected(stock);
    setQuery(`${stock.symbol} â€” ${stock.company_name}`);
    setSuggestions([]);
    setError("");
  };

  const updateQuery = (value) => {
    setSelected(null);
    setQuery(value);
    setError("");
  };

  const addHolding = async (event) => {
    event.preventDefault();
    if (busy) return;

    if (!selected) {
      setError("Choose a stock from the dataset suggestions.");
      return;
    }

    const parsedQuantity = Number(quantity);
    const parsedPrice = Number(price);
    if (!(parsedQuantity > 0)) {
      setError("Quantity must be greater than zero.");
      return;
    }
    if (!(parsedPrice > 0)) {
      setError("Purchase price must be greater than zero.");
      return;
    }

    setBusy(true);
    setError("");
    setFlash("");
    try {
      await api.addHolding({
        symbol: selected.symbol,
        quantity: parsedQuantity,
        purchase_price: parsedPrice,
        purchase_date: purchaseDate,
        note: note.trim() || null,
      });
      setFlash(`Added ${selected.symbol} to your portfolio.`);
      setSelected(null);
      setQuery("");
      setQuantity("");
      setPrice("");
      setNote("");
      setSuggestions([]);
      refresh();
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  };

  const removeHolding = async (symbol) => {
    setRemoving(symbol);
    setError("");
    try {
      await api.removeHolding(symbol);
      setFlash(`Removed ${symbol}.`);
      refresh();
    } catch (err) {
      setError(err.message);
    } finally {
      setRemoving("");
    }
  };

  return (
    <div className="panel-stack">
      <Panel
        title="My portfolio"
        tag={
          portfolio
            ? `${portfolio.count} position${portfolio.count === 1 ? "" : "s"}`
            : ""
        }
        sub="Prices are the latest closes in the 2017 dataset. Buys merge into a weighted-average cost."
      >
        <form className="holding-form" onSubmit={addHolding} noValidate>
          <div className="field holding-search">
            <label className="field-label" htmlFor="stockQuery">
              Find a stock
            </label>
            <div
              className={`input-line${error && !selected ? " invalid" : ""}`}
            >
              <input
                id="stockQuery"
                type="text"
                placeholder="Search AAPL or Apple"
                autoComplete="off"
                value={query}
                onChange={(event) => updateQuery(event.target.value)}
              />
            </div>
            {suggestions.length > 0 && (
              <div className="suggestions">
                {suggestions.map((stock) => (
                  <button
                    key={stock.symbol}
                    type="button"
                    className="suggestion"
                    onClick={() => chooseStock(stock)}
                  >
                    <b>{stock.symbol}</b>
                    <span>{stock.company_name}</span>
                    <span className="suggestion-sector">{stock.sector}</span>
                  </button>
                ))}
              </div>
            )}
          </div>

          <div className="field">
            <label className="field-label" htmlFor="quantity">
              Quantity
            </label>
            <div className="input-line">
              <input
                id="quantity"
                type="number"
                min="0"
                step="0.0001"
                placeholder="10"
                value={quantity}
                onChange={(event) => setQuantity(event.target.value)}
              />
            </div>
          </div>

          <div className="field">
            <label className="field-label" htmlFor="purchasePrice">
              Buy price (USD)
            </label>
            <div className="input-line">
              <input
                id="purchasePrice"
                type="number"
                min="0"
                step="0.01"
                placeholder="150.00"
                value={price}
                onChange={(event) => setPrice(event.target.value)}
              />
            </div>
          </div>

          <div className="field">
            <label className="field-label" htmlFor="purchaseDate">
              Purchase date
            </label>
            <div className="input-line">
              <input
                id="purchaseDate"
                type="date"
                max={new Date().toISOString().slice(0, 10)}
                value={purchaseDate}
                onChange={(event) => setPurchaseDate(event.target.value)}
              />
            </div>
          </div>

          <button
            type="submit"
            className="btn-lime btn-small"
            disabled={busy}
          >
            {busy ? "Adding..." : "Add holding"}
          </button>

          <div className="field field-span">
            <label className="field-label" htmlFor="note">
              Journal note (optional)
            </label>
            <div className="input-line">
              <input
                id="note"
                type="text"
                maxLength={280}
                placeholder="Why are you buying? e.g. adding tech exposure"
                value={note}
                onChange={(event) => setNote(event.target.value)}
              />
            </div>
          </div>
        </form>

        {error && (
          <p className="error" role="alert">
            {error}
          </p>
        )}
        {flash && (
          <p className="notice" role="status">
            {flash}
          </p>
        )}

        {portfolio && portfolio.count > 0 ? (
          <div className="table-wrap">
            <table className="data-table">
              <thead>
                <tr>
                  <th>Stock</th>
                  <th>Qty</th>
                  <th>
                    <Term term="cost basis">Avg cost</Term>
                  </th>
                  <th>Last</th>
                  <th>
                    <Term term="market value">Value</Term>
                  </th>
                  <th>
                    <Term term="unrealized p/l">P/L</Term>
                  </th>
                  <th>Weight</th>
                  <th aria-label="Actions" />
                </tr>
              </thead>
              <tbody>
                {portfolio.holdings.map((holding) => (
                  <tr key={holding.symbol}>
                    <td>
                      <span className="row-symbol">{holding.symbol}</span>
                      <span className="row-company">{holding.company_name}</span>
                    </td>
                    <td className="num">{formatQuantity(holding.quantity)}</td>
                    <td className="num">
                      {formatMarket(holding.purchase_price)}
                    </td>
                    <td className="num">
                      {holding.priced ? formatMarket(holding.latest_close) : "â€”"}
                    </td>
                    <td className="num">
                      {holding.priced ? formatMarket(holding.market_value) : "â€”"}
                    </td>
                    <td className={`num ${tone(holding.unrealized_pl)}`}>
                      {holding.priced
                        ? formatMarket(holding.unrealized_pl)
                        : "â€”"}
                      {holding.priced && (
                        <span className="cell-sub">
                          {formatSignedPercent(holding.return_percent)}
                        </span>
                      )}
                    </td>
                    <td className="num">
                      {formatPercent(holding.allocation_percent, 1)}
                    </td>
                    <td className="num">
                      <button
                        type="button"
                        className="icon-btn"
                        aria-label={`Remove ${holding.symbol}`}
                        disabled={removing === holding.symbol}
                        onClick={() => removeHolding(holding.symbol)}
                      >
                        Ã—
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        ) : (
          <p className="empty">No holdings yet. Add your first stock above.</p>
        )}
      </Panel>

      <Panel
        title="Investment journal"
        tag={`${journal.length} entries`}
        sub="Every buy and removal is recorded automatically, with any note you add."
      >
        {journalError && <p className="error">{journalError}</p>}
        {journal.length === 0 ? (
          <p className="empty">
            Your journal is empty. Notes you attach to buys appear here.
          </p>
        ) : (
          <ul className="journal-list">
            {journal.map((entry) => (
              <li className={`journal-row ${entry.action}`} key={entry.id}>
                <span className="journal-mark">
                  {entry.action === "buy" ? "+" : "âˆ’"}
                </span>
                <span className="journal-main">
                  <span className="journal-title">
                    {entry.action === "buy" ? "Bought" : "Removed"}{" "}
                    {formatQuantity(entry.quantity)} {entry.symbol}
                    {entry.price ? ` @ ${formatMarket(entry.price)}` : ""}
                  </span>
                  <span className="journal-sub">
                    {entry.company_name || "Unknown"} Â·{" "}
                    {new Date(entry.created_at).toLocaleString()}
                  </span>
                  {entry.note && <span className="journal-note">{entry.note}</span>}
                </span>
              </li>
            ))}
          </ul>
        )}
      </Panel>
    </div>
  );
}
```

---

## `src\components\workspace\Watchlist.jsx`

```jsx
import { useEffect, useState } from "react";
import { Term } from "../../beginner.jsx";
import { api } from "../../api";
import { formatMarket, formatSignedPercent } from "../../utils";
import { Panel } from "./parts.jsx";

export default function Watchlist({ refreshToken }) {
  const [items, setItems] = useState([]);
  const [query, setQuery] = useState("");
  const [suggestions, setSuggestions] = useState([]);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState("");
  const [loading, setLoading] = useState(true);

  const load = async () => {
    try {
      const data = await api.watchlist();
      setItems(data.items);
      setError("");
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    load();
  }, [refreshToken]);

  useEffect(() => {
    const term = query.trim();
    if (!term) {
      setSuggestions([]);
      return undefined;
    }

    let alive = true;
    const timer = setTimeout(async () => {
      try {
        const data = await api.searchStocks(term);
        if (alive) setSuggestions(data.results);
      } catch {
        if (alive) setSuggestions([]);
      }
    }, 180);

    return () => {
      alive = false;
      clearTimeout(timer);
    };
  }, [query]);

  const add = async (symbol) => {
    setBusy(symbol);
    setError("");
    try {
      const data = await api.addWatch(symbol);
      setItems(data.items);
      setQuery("");
      setSuggestions([]);
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy("");
    }
  };

  const remove = async (symbol) => {
    setBusy(symbol);
    setError("");
    try {
      const data = await api.removeWatch(symbol);
      setItems(data.items);
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy("");
    }
  };

  const watched = new Set(items.map((item) => item.symbol));

  return (
    <Panel
      title="Smart watchlist"
      tag={`${items.length} tracked`}
      sub={
        <>
          Track stocks without buying them. Change is measured from the first
          close recorded when you add a symbol, and refreshes whenever newer
          data is available.
        </>
      }
    >
      <div className="watch-form">
        <div className="field holding-search">
          <label className="field-label" htmlFor="watchQuery">
            Add a stock
          </label>
          <div className="input-line">
            <input
              id="watchQuery"
              type="text"
              placeholder="Search a symbol or company"
              autoComplete="off"
              value={query}
              onChange={(event) => setQuery(event.target.value)}
            />
          </div>
          {suggestions.length > 0 && (
            <div className="suggestions">
              {suggestions.map((stock) => (
                <button
                  key={stock.symbol}
                  type="button"
                  className="suggestion"
                  disabled={watched.has(stock.symbol) || busy === stock.symbol}
                  onClick={() => add(stock.symbol)}
                >
                  <b>{stock.symbol}</b>
                  <span>{stock.company_name}</span>
                  <span className="suggestion-sector">
                    {watched.has(stock.symbol) ? "tracked" : stock.sector}
                  </span>
                </button>
              ))}
            </div>
          )}
        </div>
      </div>

      {error && <p className="error">{error}</p>}
      {loading ? (
        <p className="dash-loading">Loading watchlist...</p>
      ) : items.length === 0 ? (
        <p className="empty">
          Nothing tracked yet. Add a stock above to monitor its 2017 movement.
        </p>
      ) : (
        <div className="table-wrap">
          <table className="data-table">
            <thead>
              <tr>
                <th>Stock</th>
                <th>Added</th>
                <th>First close</th>
                <th>Latest close</th>
                <th>
                  <Term term="watchlist">Change</Term>
                </th>
                <th aria-label="Actions" />
              </tr>
            </thead>
            <tbody>
              {items.map((item) => (
                <tr key={item.symbol}>
                  <td>
                    <span className="row-symbol">{item.symbol}</span>
                    <span className="row-company">{item.company_name}</span>
                  </td>
                  <td className="num">
                    {new Date(item.added_at).toLocaleDateString()}
                  </td>
                  <td className="num">{formatMarket(item.first_price)}</td>
                  <td className="num">{formatMarket(item.latest_close)}</td>
                  <td
                    className={`num ${
                      item.change > 0 ? "up" : item.change < 0 ? "down" : ""
                    }`}
                  >
                    {formatMarket(item.change)}
                    <span className="cell-sub">
                      {formatSignedPercent(item.change_percent)}
                    </span>
                  </td>
                  <td className="num">
                    <button
                      type="button"
                      className="icon-btn"
                      aria-label={`Stop tracking ${item.symbol}`}
                      disabled={busy === item.symbol}
                      onClick={() => remove(item.symbol)}
                    >
                      Ã—
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </Panel>
  );
}
```

---

## `src\components\workspace\WorkspaceNav.jsx`

```jsx
export default function WorkspaceNav({
  segments,
  activeSegment,
  onSelect,
  user,
  profileLabel,
  onLogout,
}) {
  return (
    <aside className="ws-rail" aria-label="Workspace sections">
      <div className="ws-rail-head">
        <span className="ws-rail-kicker">Segmented workspace</span>
        <span className="ws-rail-count">
          {segments.length.toString().padStart(2, "0")} sections
        </span>
      </div>

      <nav className="ws-segments">
        {segments.map((segment) => {
          const active = segment.id === activeSegment;
          return (
            <button
              key={segment.id}
              type="button"
              className={`ws-segment${active ? " active" : ""}`}
              aria-current={active ? "true" : undefined}
              onClick={() => onSelect(segment)}
            >
              <span className="ws-segment-index">{segment.index}</span>
              <span className="ws-segment-body">
                <span className="ws-segment-label">{segment.label}</span>
                <span className="ws-segment-title">{segment.title}</span>
              </span>
              <span className="ws-segment-arrow" aria-hidden="true">
                {active ? "âˆ’" : "+"}
              </span>
            </button>
          );
        })}
      </nav>

      <div className="ws-rail-account">
        <div className="ws-account-copy">
          <span className="ws-account-name">{user?.name}</span>
          <span className="ws-account-meta">{profileLabel}</span>
        </div>
        <button type="button" className="btn-ghost btn-small" onClick={onLogout}>
          Sign out
        </button>
      </div>
    </aside>
  );
}
```

---

## `src\config.js`

```javascript
export const appConfig = {
  brand: {
    name: "InvestIQ",
    tagline: "Smart Portfolio Intelligence",
  },
  currency: "â‚¹",
  minAccountBalance: 1000,
  navLinks: [
    "My Workspace",
    "Market Intelligence",
    "Smart Insights",
    "Learning Centre",
    "Reports & Account",
  ],
  tickerItems: [
    { symbol: "NIFTY 50", value: "24,312.40", change: "-1.24%", direction: "down" },
    { symbol: "SENSEX", value: "79,842.10", change: "-0.96%", direction: "down" },
    { symbol: "RELIANCE", value: "1,284.50", change: "+0.62%", direction: "up" },
    { symbol: "TCS", value: "3,412.85", change: "-0.41%", direction: "down" },
    { symbol: "HDFCBANK", value: "1,702.30", change: "+1.08%", direction: "up" },
    { symbol: "INFY", value: "1,548.20", change: "-1.12%", direction: "down" },
    { symbol: "BANKNIFTY", value: "51,204.75", change: "-1.41%", direction: "down" },
    { symbol: "NASDAQ", value: "17,982.33", change: "+0.42%", direction: "up" },
  ],
  copy: {
    login: {
      kicker: "Investor onboarding",
      titleStart: "Smart investing built for",
      titleEmphasis: "modern",
      titleEnd: "portfolios.",
      description:
        "Tell us a little about yourself and we'll shape stock ideas, risk and guidance around your life â€” not a generic template.",
      stats: [
        { value: "â‚¹0", label: "Hidden fees" },
        { value: "2 min", label: "To your first plan" },
        { value: "AI", label: "Guided picks" },
      ],
      dataNote: "Market data from",
      trustLogos: ["NSE", "BSE", "NASDAQ", "NYSE", "AMFI", "SEBI"],
      formTag: "01 / 02",
      formTitle: "Create your investor profile",
      formSub: "A few details power every recommendation that follows.",
    },
    experience: {
      kicker: "Experience level",
      titleStart: "How do you like to",
      titleEmphasis: "invest?",
      titleEnd: "",
      description:
        "This shapes how much risk we surface, how we explain ideas, and how deep the analytics go.",
    },
    dashboard: {
      kicker: "Live workspace",
      description:
        "Holdings, risk, recommendations and lessons â€” all computed from the imported 2017 market dataset.",
      marketNote:
        "Prices shown are the latest closes in the 2017 dataset. Historical analysis, not investment advice.",
    },
  },
  fallingTickers: {
    count: 26,
    symbols: [
      "RELIANCE",
      "TCS",
      "INFY",
      "HDFCBANK",
      "ITC",
      "SBIN",
      "ADANIENT",
      "WIPRO",
      "TATAMOTORS",
      "BAJFINANCE",
      "HINDUNILVR",
      "MARUTI",
      "ZOMATO",
      "DLF",
      "SUZLON",
      "IDEA",
      "PAYTM",
      "NYKAA",
    ],
  },
  experienceLevels: [
    {
      id: "beginner",
      label: "Beginner",
      title: "Keep it simple",
      description:
        "New to the markets. I want guided, lower-risk ideas explained in plain English.",
      points: ["Curated low-risk picks", "Guided allocation", "Learn as you invest"],
    },
    {
      id: "intermediate",
      label: "Intermediate",
      title: "Balance growth and risk",
      description:
        "I have invested before and I'm comfortable with a balanced mix and the odd sector bet.",
      points: ["Balanced portfolios", "Sector opportunities", "Risk guardrails"],
    },
    {
      id: "advanced",
      label: "Advanced",
      title: "Go deep on data",
      description:
        "I'm an active investor. Give me detailed analytics, custom screens and sharper tools.",
      points: ["Deep analytics", "Custom stock screens", "Advanced strategies"],
    },
  ],
};
```

---

## `src\glossary.js`

```javascript
export const GLOSSARY = {
  volatility:
    "How much a stock's daily returns bounce around their average. Higher volatility means a wider range of outcomes. Annualized by multiplying daily standard deviation by âˆš252.",
  hhi: "Herfindahl-Hirschman Index: each position's weight squared, then summed. 1.0 means one holding; lower means more spread out.",
  "effective positions":
    "1 Ã· HHI. A portfolio with HHI 0.25 behaves roughly like four equal-sized holdings.",
  "risk-adjusted ratio":
    "Annualized return divided by annualized volatility. Higher means more return for each unit of risk taken.",
  "annualized return":
    "The 2017 close-to-close growth scaled to a one-year (252 trading day) basis. Historical, not a forecast.",
  concentration:
    "How much of the portfolio sits in a single position. Above 25% in one stock starts to dominate outcomes.",
  diversification:
    "Spreading money across assets that do not all move together, so one bad outcome does not sink the portfolio.",
  correlation:
    "How closely two stocks move together, from -1 to +1. Low or negative correlation improves diversification.",
  drawdown:
    "The peak-to-trough fall in price. Max drawdown shows the worst loss an investor would have felt in the period.",
  "sector weight":
    "The share of your portfolio that sits in one industry group, such as Technology or Energy.",
  "market value":
    "Quantity Ã— latest close in the dataset. Cost basis is what you paid; the difference is unrealized profit or loss.",
  "cost basis":
    "Total amount paid for a holding: quantity multiplied by your weighted-average purchase price.",
  "unrealized p/l":
    "Paper profit or loss: current market value minus cost basis. It is only realized when you sell.",
  "risk profile":
    "A conservative, moderate or aggressive label that decides the volatility cap used for recommendations.",
  "watchlist":
    "Stocks you track without owning. Change is measured from the first close recorded when you added them.",
};
```

---

## `src\main.jsx`

```jsx
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import App from "./App.jsx";
import "./styles.css";

createRoot(document.getElementById("root")).render(
  <StrictMode>
    <App />
  </StrictMode>
);
```

---

## `src\styles.css`

```css
:root {
  --bg: #040505;
  --panel: #0a0d0d;
  --ink: #eef3f2;
  --muted: #9aa7a5;
  --faint: #5f6c6a;
  --steel: #a7bac4;
  --line: rgba(210, 220, 226, 0.14);
  --line-strong: rgba(210, 220, 226, 0.3);
  --lime: #ccfe09;
  --lime-soft: #e4ff6b;
  --lime-ink: #080a02;
  --rose: #ff8f8f;
  --font-sans: "Instrument Sans", "Segoe UI", system-ui, -apple-system,
    sans-serif;
  --font-serif: "Instrument Serif", Georgia, "Times New Roman", serif;
  --font-mono: "IBM Plex Mono", "Cascadia Code", Consolas, monospace;
}

* {
  box-sizing: border-box;
}

html,
body,
#root {
  min-height: 100%;
}

body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font-family: var(--font-sans);
  font-size: 15px;
  -webkit-font-smoothing: antialiased;
  text-rendering: optimizeLegibility;
  overflow-x: hidden;
}

::selection {
  background: var(--lime);
  color: var(--lime-ink);
}

a {
  color: inherit;
}

button {
  font: inherit;
  color: inherit;
}

:focus-visible {
  outline: 2px solid var(--lime);
  outline-offset: 3px;
}

.app {
  position: relative;
  min-height: 100vh;
}

/* ---------- atmosphere ---------- */

.bg-glow {
  position: fixed;
  inset: 0;
  z-index: 0;
  pointer-events: none;
  background:
    radial-gradient(760px 520px at 82% -8%, rgba(204, 254, 9, 0.1), transparent 66%),
    radial-gradient(680px 560px at -6% 104%, rgba(113, 142, 158, 0.12), transparent 70%);
}

.bg-grain {
  position: fixed;
  inset: 0;
  z-index: 0;
  pointer-events: none;
  opacity: 0.11;
  mix-blend-mode: soft-light;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='140' height='140'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='0.6'/%3E%3C/svg%3E");
}

.falling-layer {
  position: fixed;
  inset: 0;
  z-index: 0;
  overflow: hidden;
  pointer-events: none;
  opacity: 0.5;
  -webkit-mask-image: linear-gradient(to bottom, transparent, #000 16%, #000 84%, transparent);
  mask-image: linear-gradient(to bottom, transparent, #000 16%, #000 84%, transparent);
}

.falling-chip {
  position: absolute;
  top: -80px;
  display: inline-flex;
  align-items: baseline;
  gap: 7px;
  font-family: var(--font-mono);
  font-size: var(--size, 12px);
  letter-spacing: 0.06em;
  white-space: nowrap;
  color: rgba(255, 143, 143, 0.44);
  animation: chip-fall var(--duration, 15s) linear infinite;
  animation-delay: var(--delay, 0s);
  will-change: transform, opacity;
}

.falling-chip.up {
  color: rgba(204, 254, 9, 0.36);
}

.chip-change {
  font-size: 0.85em;
  opacity: 0.8;
}

@keyframes chip-fall {
  0% {
    transform: translate3d(0, 0, 0) rotate(0deg);
    opacity: 0;
  }
  8% {
    opacity: 1;
  }
  90% {
    opacity: 1;
  }
  100% {
    transform: translate3d(var(--drift, 0px), 118vh, 0) rotate(var(--spin, 0deg));
    opacity: 0;
  }
}

/* ---------- page frame ---------- */

.page {
  position: relative;
  z-index: 1;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.page-main {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: clamp(34px, 6vh, 76px) 0;
}

.shell {
  width: min(1360px, 100%);
  margin: 0 auto;
  padding: 0 clamp(20px, 4vw, 56px);
}

.screen-enter {
  animation: rise-in 0.65s cubic-bezier(0.22, 1, 0.36, 1) both;
}

@keyframes rise-in {
  from {
    opacity: 0;
    transform: translateY(18px);
  }
  to {
    opacity: 1;
    transform: none;
  }
}

/* ---------- nav ---------- */

.nav {
  border-bottom: 1px solid var(--line);
}

.nav-inner {
  width: min(1360px, 100%);
  margin: 0 auto;
  padding: 0 clamp(20px, 4vw, 56px);
  height: 72px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 24px;
}

.brand {
  display: inline-flex;
  align-items: center;
  gap: 11px;
  text-decoration: none;
}

.brand-mark {
  width: 24px;
  height: 24px;
  display: grid;
  place-items: center;
  background: var(--lime);
  color: var(--lime-ink);
}

.brand-word {
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.24em;
  text-transform: uppercase;
}

.nav-links {
  display: flex;
  align-items: center;
  gap: clamp(20px, 2.8vw, 36px);
}

.nav-links a {
  font-family: var(--font-mono);
  font-size: 10.5px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--muted);
  text-decoration: none;
  transition: color 0.2s ease;
}

.nav-links a:hover {
  color: var(--ink);
}

.nav-actions {
  display: flex;
  align-items: center;
}

/* ---------- buttons ---------- */

.btn-lime {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  height: 52px;
  padding: 0 26px;
  border: 0;
  border-radius: 999px;
  background: var(--lime);
  color: var(--lime-ink);
  font-family: var(--font-mono);
  font-size: 11.5px;
  font-weight: 500;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  text-decoration: none;
  white-space: nowrap;
  cursor: pointer;
  transition: transform 0.18s ease, background 0.18s ease, opacity 0.18s ease;
}

.btn-lime:hover {
  background: var(--lime-soft);
  transform: translateY(-1px);
}

.btn-lime:active {
  transform: translateY(0);
}

.btn-lime:disabled {
  background: rgba(210, 220, 226, 0.12);
  color: var(--faint);
  cursor: not-allowed;
  transform: none;
}

.btn-lime .arrow {
  font-size: 14px;
  line-height: 1;
}

.btn-nav {
  height: 38px;
  padding: 0 18px;
  font-size: 10px;
}

.btn-block {
  width: 100%;
}

.btn-ghost {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  height: 42px;
  padding: 0 20px;
  border: 1px solid var(--line-strong);
  border-radius: 999px;
  background: transparent;
  color: var(--muted);
  font-family: var(--font-mono);
  font-size: 10.5px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  cursor: pointer;
  transition: color 0.2s ease, border-color 0.2s ease;
}

.btn-ghost:hover {
  color: var(--ink);
  border-color: var(--ink);
}

/* ---------- typography ---------- */

.kicker {
  display: flex;
  align-items: center;
  gap: 12px;
  margin: 0;
  font-family: var(--font-mono);
  font-size: 10px;
  font-weight: 500;
  letter-spacing: 0.22em;
  text-transform: uppercase;
  color: var(--steel);
}

.kicker-index {
  color: var(--lime);
}

.kicker::after {
  content: "";
  width: 46px;
  height: 1px;
  background: var(--line-strong);
}

.display {
  margin: 24px 0 22px;
  font-size: clamp(2.6rem, 5.4vw, 4.8rem);
  font-weight: 500;
  line-height: 0.98;
  letter-spacing: -0.045em;
  max-width: 16ch;
}

.display em {
  font-family: var(--font-serif);
  font-style: italic;
  font-weight: 400;
  font-size: 1.02em;
  letter-spacing: -0.015em;
  color: var(--lime);
}

.display-sm {
  font-size: clamp(2.2rem, 4.2vw, 3.5rem);
  max-width: 20ch;
}

.hero-copy {
  margin: 0;
  max-width: 48ch;
  font-size: 14.5px;
  line-height: 1.7;
  color: var(--muted);
}

.mono-tag {
  font-family: var(--font-mono);
  font-size: 9.5px;
  font-weight: 500;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: var(--faint);
  white-space: nowrap;
}

/* ---------- login ---------- */

.login-grid {
  display: grid;
  grid-template-columns: 1.08fr 0.92fr;
  align-items: center;
  gap: clamp(36px, 5.5vw, 84px);
}

.hero-stats {
  display: flex;
  flex-wrap: wrap;
  gap: 0;
  margin-top: 40px;
  padding-top: 24px;
  border-top: 1px solid var(--line);
}

.stat {
  display: flex;
  flex-direction: column;
  gap: 7px;
  padding-right: clamp(20px, 3vw, 36px);
  margin-right: clamp(20px, 3vw, 36px);
  border-right: 1px solid var(--line);
}

.stat:last-child {
  border-right: 0;
  padding-right: 0;
  margin-right: 0;
}

.stat-value {
  font-family: var(--font-mono);
  font-size: 1.02rem;
  color: var(--ink);
  letter-spacing: -0.02em;
}

.stat-label {
  font-family: var(--font-mono);
  font-size: 9.5px;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: var(--faint);
}

.trust {
  display: flex;
  flex-direction: column;
  gap: 14px;
  margin-top: 38px;
}

.trust-label {
  font-family: var(--font-mono);
  font-size: 9.5px;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: var(--faint);
}

.trust-logos {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 12px 28px;
}

.trust-logo {
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.16em;
  color: rgba(167, 186, 196, 0.5);
}

.form-panel {
  position: relative;
  display: flex;
  flex-direction: column;
  gap: 20px;
  padding: clamp(24px, 3vw, 34px);
  border: 1px solid var(--line);
  background: linear-gradient(180deg, #0b0e0d 0%, #070909 100%);
  scroll-margin-top: 96px;
}

.form-panel::before {
  content: "";
  position: absolute;
  top: -1px;
  left: -1px;
  width: 72px;
  height: 2px;
  background: var(--lime);
}

.panel-head {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 16px;
}

.panel-head h2 {
  margin: 0;
  font-size: 1.45rem;
  font-weight: 600;
  letter-spacing: -0.03em;
  line-height: 1.15;
}

.panel-sub {
  margin: -8px 0 0;
  font-size: 13px;
  line-height: 1.6;
  color: var(--muted);
}

.field {
  display: flex;
  flex-direction: column;
  gap: 8px;
  min-width: 0;
}

.field-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
}

.field-label {
  font-family: var(--font-mono);
  font-size: 9.5px;
  font-weight: 500;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: var(--faint);
}

.input-line {
  display: flex;
  align-items: center;
  gap: 10px;
  border-bottom: 1px solid var(--line-strong);
  transition: border-color 0.2s ease;
}

.input-line:focus-within {
  border-color: var(--lime);
}

.input-line.invalid {
  border-color: var(--rose);
}

.input-line input {
  flex: 1;
  min-width: 0;
  height: 44px;
  border: 0;
  outline: 0;
  background: none;
  color: var(--ink);
  font-family: var(--font-sans);
  font-size: 15px;
  letter-spacing: -0.01em;
}

.input-line input::placeholder {
  color: #4e5a58;
}

input[type="number"]::-webkit-outer-spin-button,
input[type="number"]::-webkit-inner-spin-button {
  -webkit-appearance: none;
  margin: 0;
}

input[type="number"] {
  -moz-appearance: textfield;
  appearance: textfield;
}

.prefix {
  font-family: var(--font-mono);
  font-size: 12px;
  color: var(--steel);
}

.error {
  margin: 0;
  font-family: var(--font-mono);
  font-size: 9.5px;
  letter-spacing: 0.06em;
  color: var(--rose);
}

.choice-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  border: 1px solid var(--line-strong);
}

.choice-row button {
  padding: 13px 12px;
  border: 0;
  background: transparent;
  color: var(--muted);
  font-family: var(--font-mono);
  font-size: 10.5px;
  font-weight: 500;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  cursor: pointer;
  transition: background 0.18s ease, color 0.18s ease;
}

.choice-row button + button {
  border-left: 1px solid var(--line-strong);
}

.choice-row button:hover {
  color: var(--ink);
}

.choice-row button.active {
  background: var(--lime);
  color: var(--lime-ink);
}

.form-note {
  margin: 0;
  text-align: center;
  font-family: var(--font-mono);
  font-size: 9.5px;
  letter-spacing: 0.06em;
  color: var(--faint);
}

/* ---------- experience ---------- */

.experience-grid {
  display: grid;
  grid-template-columns: 0.92fr 1.08fr;
  align-items: start;
  gap: clamp(36px, 5.5vw, 88px);
}

.profile-list {
  margin: 38px 0 0;
  border-top: 1px solid var(--line);
}

.profile-list > div {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 20px;
  padding: 13px 0;
  border-bottom: 1px solid var(--line);
}

.profile-list dt {
  font-family: var(--font-mono);
  font-size: 9.5px;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: var(--faint);
}

.profile-list dd {
  margin: 0;
  font-size: 13px;
  color: var(--ink);
  text-align: right;
}

.back-link {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  margin-top: 30px;
  padding: 0;
  border: 0;
  background: none;
  color: var(--muted);
  font-family: var(--font-mono);
  font-size: 10.5px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  cursor: pointer;
  transition: color 0.2s ease;
}

.back-link:hover {
  color: var(--lime);
}

.level-panel {
  border-top: 1px solid var(--line);
}

.level-row {
  display: grid;
  grid-template-columns: 44px 1fr 24px;
  align-items: start;
  gap: 18px;
  width: 100%;
  padding: 26px 16px;
  border: 0;
  border-bottom: 1px solid var(--line);
  background: transparent;
  color: var(--ink);
  text-align: left;
  cursor: pointer;
  transition: background 0.2s ease, box-shadow 0.2s ease;
}

.level-row:hover {
  background: rgba(210, 220, 226, 0.03);
}

.level-row.selected {
  background: linear-gradient(90deg, rgba(204, 254, 9, 0.07), transparent 72%);
  box-shadow: inset 2px 0 0 var(--lime);
}

.level-index {
  padding-top: 2px;
  font-family: var(--font-mono);
  font-size: 12px;
  color: var(--faint);
}

.level-row.selected .level-index {
  color: var(--lime);
}

.level-main {
  display: flex;
  flex-direction: column;
  min-width: 0;
}

.level-top {
  display: flex;
  align-items: baseline;
  flex-wrap: wrap;
  gap: 6px 14px;
}

.level-label {
  font-family: var(--font-mono);
  font-size: 9.5px;
  font-weight: 500;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: var(--steel);
}

.level-title {
  font-size: 19px;
  font-weight: 600;
  letter-spacing: -0.02em;
}

.level-desc {
  display: block;
  max-width: 54ch;
  margin-top: 9px;
  font-size: 13.5px;
  line-height: 1.6;
  color: var(--muted);
}

.level-points {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 15px;
}

.level-point {
  padding: 5px 10px;
  border: 1px solid var(--line);
  border-radius: 999px;
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.09em;
  text-transform: uppercase;
  color: var(--steel);
}

.level-radio {
  position: relative;
  justify-self: end;
  width: 20px;
  height: 20px;
  margin-top: 2px;
  border: 1px solid var(--line-strong);
  border-radius: 50%;
  transition: border-color 0.2s ease;
}

.level-row.selected .level-radio {
  border-color: var(--lime);
}

.level-row.selected .level-radio::after {
  content: "";
  position: absolute;
  inset: 4px;
  border-radius: 50%;
  background: var(--lime);
}

.exp-actions {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
  padding-top: 26px;
}

.exp-hint {
  font-family: var(--font-mono);
  font-size: 9.5px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--faint);
}

/* ---------- dashboard ---------- */

.dashboard-wrap {
  max-width: 1120px;
  margin: 0 auto;
}

.metric-row {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  margin: 42px 0;
  border-top: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
}

.metric {
  padding: 22px 24px;
  border-left: 1px solid var(--line);
}

.metric:first-child {
  padding-left: 0;
  border-left: 0;
}

.metric dt {
  margin-bottom: 10px;
  font-family: var(--font-mono);
  font-size: 9.5px;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: var(--faint);
}

.metric dd {
  margin: 0;
  font-size: clamp(1.05rem, 1.8vw, 1.35rem);
  font-weight: 500;
  letter-spacing: -0.02em;
}

.next-panel {
  padding: clamp(22px, 3vw, 34px);
  border: 1px dashed var(--line-strong);
  background: rgba(10, 13, 13, 0.55);
}

.next-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
}

.badge {
  padding: 5px 11px;
  border: 1px solid rgba(204, 254, 9, 0.4);
  border-radius: 999px;
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--lime);
  white-space: nowrap;
}

.next-panel h2 {
  margin: 20px 0 8px;
  font-size: clamp(1.3rem, 2.3vw, 1.75rem);
  font-weight: 500;
  letter-spacing: -0.03em;
}

.next-panel p {
  margin: 0;
  max-width: 58ch;
  font-size: 13.5px;
  line-height: 1.65;
  color: var(--muted);
}

.skeleton {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-top: 24px;
}

.skeleton-row {
  display: flex;
  gap: 10px;
}

.sk {
  display: block;
  height: 30px;
  border: 1px solid var(--line);
  background: linear-gradient(
    90deg,
    rgba(210, 220, 226, 0.07),
    rgba(210, 220, 226, 0.02)
  );
}

.sk-wide {
  flex: 2.2;
}

.sk-mid {
  flex: 1.4;
}

.sk-short {
  flex: 0.9;
}

.dash-actions {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 16px;
  margin-top: 32px;
}

/* ---------- ticker ---------- */

.ticker {
  position: relative;
  z-index: 2;
  overflow: hidden;
  border-top: 1px solid var(--line);
  background: rgba(4, 5, 5, 0.7);
}

.ticker-track {
  display: flex;
  width: max-content;
  animation: ticker-scroll 60s linear infinite;
  will-change: transform;
}

.ticker-group {
  display: flex;
  align-items: center;
}

.ticker-item {
  display: inline-flex;
  align-items: baseline;
  gap: 9px;
  padding: 13px 0 13px 26px;
  font-family: var(--font-mono);
  font-size: 10.5px;
  letter-spacing: 0.08em;
  color: var(--steel);
  white-space: nowrap;
}

.ticker-item b {
  font-weight: 500;
  color: var(--ink);
}

.ticker-value {
  color: var(--muted);
}

.ticker-change.down {
  color: var(--rose);
}

.ticker-change.up {
  color: var(--lime);
}

.ticker-sep {
  padding-left: 17px;
  color: var(--faint);
}

@keyframes ticker-scroll {
  to {
    transform: translateX(-50%);
  }
}

/* ---------- responsive ---------- */

@media (max-width: 1080px) {
  .nav-links {
    display: none;
  }

  .login-grid,
  .experience-grid {
    gap: 44px;
  }
}

@media (max-width: 900px) {
  .login-grid {
    grid-template-columns: 1fr;
    align-items: start;
  }

  .display {
    max-width: 20ch;
  }

  .form-panel {
    max-width: 640px;
  }

  .experience-grid {
    grid-template-columns: 1fr;
  }

  .metric-row {
    grid-template-columns: 1fr 1fr;
  }

  .metric {
    padding: 20px 20px;
    border-top: 1px solid var(--line);
  }

  .metric:nth-child(odd) {
    padding-left: 0;
    border-left: 0;
  }

  .metric:nth-child(-n + 2) {
    border-top: 0;
  }
}

@media (max-width: 620px) {
  .nav-inner {
    height: 62px;
  }

  .brand-word {
    font-size: 11px;
    letter-spacing: 0.18em;
  }

  .display {
    font-size: clamp(2.35rem, 10.5vw, 3.2rem);
  }

  .hero-stats {
    flex-direction: column;
    gap: 14px;
  }

  .stat {
    flex-direction: row;
    align-items: baseline;
    gap: 12px;
    padding: 0;
    margin: 0;
    border-right: 0;
  }

  .stat-label {
    margin-top: 0;
  }

  .field-row {
    grid-template-columns: 1fr;
  }

  .input-line input {
    font-size: 16px;
  }

  .exp-actions {
    flex-direction: column;
    align-items: stretch;
    gap: 16px;
  }

  .exp-actions .btn-lime {
    width: 100%;
  }

  .level-row {
    grid-template-columns: 30px 1fr 20px;
    gap: 12px;
    padding: 22px 8px;
  }

  .dash-actions {
    flex-direction: column;
    align-items: flex-start;
  }

  .ticker-item {
    font-size: 10px;
  }
}

@media (prefers-reduced-motion: reduce) {
  .falling-layer {
    display: none;
  }

  .ticker-track {
    animation: none;
  }

  .screen-enter {
    animation: none;
  }
}

/* ---------- auth additions ---------- */

.mode-toggle {
  display: grid;
  grid-template-columns: 1fr 1fr;
  border-bottom: 1px solid var(--line);
  margin-bottom: 2px;
}

.mode-toggle button {
  margin-bottom: -1px;
  padding: 0 0 12px;
  border: 0;
  border-bottom: 2px solid transparent;
  background: transparent;
  color: var(--faint);
  font-family: var(--font-mono);
  font-size: 9.5px;
  font-weight: 500;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  cursor: pointer;
  transition: color 0.2s ease, border-color 0.2s ease;
}

.mode-toggle button:hover {
  color: var(--ink);
}

.mode-toggle button.active {
  border-color: var(--lime);
  color: var(--lime);
}

.server-error {
  margin-top: 2px;
}

.exp-error {
  margin-top: 12px;
}

/* ---------- dashboard shell ---------- */

.dash-head {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 22px;
}

.dash-head-actions {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 12px;
}

.dash-loading {
  margin: 28px 0;
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--faint);
}

.dash-error {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  margin: 20px 0;
  padding: 12px 16px;
  border: 1px solid rgba(255, 143, 143, 0.4);
  background: rgba(255, 143, 143, 0.06);
  color: var(--rose);
  font-size: 12.5px;
}

.dashboard-metrics {
  margin: 38px 0 28px;
}

.metric-sub {
  margin-left: 10px;
  font-family: var(--font-mono);
  font-size: 10.5px;
  letter-spacing: 0.03em;
  opacity: 0.8;
}

.risk-text-high {
  color: var(--rose);
}

.risk-text-medium {
  color: #f0c96a;
}

.risk-text-low {
  color: var(--lime);
}

.risk-text-none {
  color: var(--muted);
}

.dash-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.42fr) minmax(0, 1fr);
  gap: 26px;
  align-items: start;
}

.dash-col {
  display: flex;
  flex-direction: column;
  gap: 26px;
  min-width: 0;
}

.panel {
  position: relative;
  padding: clamp(20px, 2.4vw, 30px);
  border: 1px solid var(--line);
  background: rgba(10, 13, 13, 0.55);
}

.panel::before {
  content: "";
  position: absolute;
  top: -1px;
  left: -1px;
  width: 56px;
  height: 2px;
  background: var(--lime);
}

.panel-head {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 16px;
}

.panel-head h2 {
  margin: 0;
  font-size: 1.3rem;
  font-weight: 600;
  letter-spacing: -0.03em;
}

.panel-sub {
  margin: 10px 0 0;
  font-size: 12.5px;
  line-height: 1.6;
  color: var(--muted);
}

.panel-note {
  margin: 12px 0 0;
  font-family: var(--font-mono);
  font-size: 9.5px;
  letter-spacing: 0.06em;
  color: var(--faint);
}

.tokenizer-form {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-top: 22px;
}

.tokenizer-textarea {
  width: 100%;
  min-height: 112px;
  resize: vertical;
  padding: 13px 14px;
  border: 1px solid var(--line-strong);
  border-radius: 2px;
  outline: none;
  background: rgba(255, 255, 255, 0.025);
  color: var(--ink);
  font: 14px/1.6 var(--font-sans);
  transition: border-color 0.18s ease, background 0.18s ease;
}

.tokenizer-textarea:focus {
  border-color: var(--lime);
  background: rgba(255, 255, 255, 0.04);
}

.tokenizer-textarea::placeholder {
  color: var(--faint);
}

.tokenizer-actions,
.tokenizer-summary,
.token-group-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
}

.tokenizer-actions .panel-note,
.tokenizer-summary .panel-note {
  margin: 0;
}

.tokenizer-results {
  display: grid;
  gap: 18px;
  margin-top: 26px;
}

.tokenizer-summary {
  align-items: flex-end;
  padding: 15px 0;
  border-top: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
}

.token-sentiment {
  display: block;
  margin-top: 5px;
  font-size: 19px;
  font-weight: 550;
  letter-spacing: -0.03em;
  text-transform: capitalize;
}

.sentiment-bullish { color: var(--lime); }
.sentiment-bearish { color: var(--rose); }
.sentiment-neutral { color: var(--muted); }

.token-group {
  display: grid;
  gap: 10px;
}

.token-group-head h3 {
  margin: 0;
  font-size: 13px;
  font-weight: 550;
}

.token-group-head > span {
  color: var(--faint);
  font: 9px var(--font-mono);
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

.token-list {
  display: flex;
  flex-wrap: wrap;
  gap: 7px;
}

.token-chip {
  max-width: 100%;
  padding: 6px 8px;
  border: 1px solid var(--line);
  color: var(--ink);
  background: rgba(255, 255, 255, 0.025);
  font: 10px/1.3 var(--font-mono);
  overflow-wrap: anywhere;
}

.token-empty {
  margin: 0;
  color: var(--faint);
  font-size: 12px;
}

.source-block + .source-block {
  margin-top: 28px;
}

.model-train-panel {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
  margin: 24px 0 18px;
  padding: 16px;
  border: 1px solid var(--line);
  background: rgba(255, 255, 255, 0.025);
}

.model-train-panel h3 {
  margin: 0;
  font-size: 14px;
  font-weight: 550;
}

.model-train-panel .panel-note {
  max-width: 58ch;
}

.model-train-result {
  margin: 18px 0 26px;
  padding: 16px;
  border: 1px solid var(--line-strong);
}

.model-train-result .risk-stats {
  margin: 0;
}

.model-train-result .risk-value {
  font-size: 20px;
}

@media (max-width: 560px) {
  .model-train-panel {
    align-items: flex-start;
    flex-direction: column;
  }
}

.source-head {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  justify-content: space-between;
  gap: 8px 16px;
  margin: 22px 0 10px;
}

.source-head h3 {
  margin: 0;
  font-size: 14px;
  font-weight: 550;
}

.source-head code {
  color: var(--faint);
  font: 9px var(--font-mono);
  overflow-wrap: anywhere;
}

.source-code {
  max-height: 620px;
  margin: 0;
  padding: 18px;
  overflow: auto;
  border: 1px solid var(--line);
  background: rgba(0, 0, 0, 0.24);
  color: #d9e4d9;
  font: 11px/1.65 var(--font-mono);
  tab-size: 4;
  white-space: pre;
}

@media (max-width: 560px) {
  .tokenizer-actions,
  .tokenizer-summary {
    align-items: flex-start;
    flex-direction: column;
  }
}

.empty {
  margin: 18px 0 0;
  font-size: 12.5px;
  line-height: 1.6;
  color: var(--faint);
}

.notice {
  margin: 10px 0 0;
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.08em;
  color: var(--lime);
}

/* ---------- holdings form ---------- */

.holding-form {
  display: grid;
  grid-template-columns: minmax(0, 1.6fr) 0.7fr 0.9fr 1fr auto;
  gap: 16px;
  align-items: end;
  margin-top: 20px;
}

.holding-search {
  position: relative;
}

.holding-form .btn-lime {
  height: 44px;
  align-self: end;
}

.suggestions {
  position: absolute;
  top: calc(100% + 6px);
  left: 0;
  right: 0;
  z-index: 30;
  max-height: 248px;
  overflow-y: auto;
  border: 1px solid var(--line-strong);
  background: #0b0e0d;
  box-shadow: 0 18px 40px rgba(0, 0, 0, 0.5);
}

.suggestion {
  display: grid;
  grid-template-columns: auto minmax(0, 1fr) auto;
  align-items: baseline;
  gap: 10px;
  width: 100%;
  padding: 10px 12px;
  border: 0;
  border-bottom: 1px solid var(--line);
  background: transparent;
  color: var(--muted);
  font-size: 12px;
  text-align: left;
  cursor: pointer;
}

.suggestion:last-child {
  border-bottom: 0;
}

.suggestion:hover {
  background: rgba(204, 254, 9, 0.06);
  color: var(--ink);
}

.suggestion b {
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.06em;
  color: var(--lime);
}

.suggestion span:not(.suggestion-sector) {
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.suggestion-sector {
  font-family: var(--font-mono);
  font-size: 8.5px;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--faint);
}

.btn-small {
  height: 38px;
  padding: 0 16px;
  font-size: 9.5px;
}

/* ---------- data table ---------- */

.table-wrap {
  margin-top: 22px;
  overflow-x: auto;
}

.data-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 12.5px;
}

.data-table th {
  padding: 9px 12px;
  border-bottom: 1px solid var(--line-strong);
  font-family: var(--font-mono);
  font-size: 8.5px;
  font-weight: 500;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--faint);
  text-align: right;
  white-space: nowrap;
}

.data-table th:first-child {
  padding-left: 0;
  text-align: left;
}

.data-table td {
  padding: 12px;
  border-bottom: 1px solid var(--line);
  color: var(--ink);
  text-align: right;
  vertical-align: top;
  white-space: nowrap;
}

.data-table td:first-child {
  padding-left: 0;
  text-align: left;
}

.data-table .num {
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.02em;
}

.row-symbol {
  display: block;
  font-family: var(--font-mono);
  font-size: 11.5px;
  font-weight: 600;
  letter-spacing: 0.08em;
}

.row-company {
  display: block;
  margin-top: 3px;
  font-size: 10.5px;
  color: var(--faint);
  white-space: normal;
}

.cell-sub {
  display: block;
  font-size: 9px;
  color: inherit;
  opacity: 0.75;
}

.up {
  color: var(--lime);
}

.down {
  color: var(--rose);
}

.icon-btn {
  width: 26px;
  height: 26px;
  display: inline-grid;
  place-items: center;
  border: 1px solid var(--line-strong);
  border-radius: 50%;
  background: transparent;
  color: var(--muted);
  font-size: 13px;
  line-height: 1;
  cursor: pointer;
  transition: color 0.2s ease, border-color 0.2s ease;
}

.icon-btn:hover {
  border-color: var(--rose);
  color: var(--rose);
}

.icon-btn:disabled {
  opacity: 0.4;
  cursor: wait;
}

/* ---------- risk ---------- */

.risk-badge-high {
  border-color: rgba(255, 143, 143, 0.5);
  color: var(--rose);
}

.risk-badge-medium {
  border-color: rgba(240, 201, 106, 0.5);
  color: #f0c96a;
}

.risk-badge-low {
  border-color: rgba(204, 254, 9, 0.4);
  color: var(--lime);
}

.risk-badge-none {
  border-color: var(--line-strong);
  color: var(--faint);
}

.risk-stats {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 14px;
  margin: 18px 0 16px;
  padding: 16px 0;
  border-top: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
}

.risk-value {
  display: block;
  font-family: var(--font-mono);
  font-size: 1.02rem;
  letter-spacing: -0.02em;
  color: var(--ink);
}

.risk-label {
  display: block;
  margin-top: 7px;
  font-family: var(--font-mono);
  font-size: 8.5px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--faint);
}

.sector-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 16px;
}

.sector-row {
  display: grid;
  grid-template-columns: 104px minmax(0, 1fr) 46px;
  align-items: center;
  gap: 10px;
}

.sector-name {
  font-size: 11px;
  color: var(--muted);
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.bar-track {
  display: block;
  height: 5px;
  background: rgba(210, 220, 226, 0.09);
}

.bar-fill {
  display: block;
  height: 100%;
  background: var(--lime);
}

.sector-row .num {
  font-family: var(--font-mono);
  font-size: 9.5px;
  color: var(--muted);
  text-align: right;
}

.alert-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin: 0;
  padding: 0;
  list-style: none;
}

.alert {
  display: flex;
  flex-direction: column;
  gap: 4px;
  padding: 10px 12px;
  border-left: 2px solid var(--line-strong);
  background: rgba(210, 220, 226, 0.03);
  font-size: 11.5px;
  line-height: 1.5;
  color: var(--muted);
}

.alert-high {
  border-left-color: var(--rose);
}

.alert-medium {
  border-left-color: #f0c96a;
}

.alert-low {
  border-left-color: var(--lime);
}

.alert-type {
  font-family: var(--font-mono);
  font-size: 8.5px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--faint);
}

/* ---------- recommendations ---------- */

.rec-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(205px, 1fr));
  gap: 12px;
  margin-top: 18px;
}

.rec-card {
  display: flex;
  flex-direction: column;
  gap: 8px;
  padding: 15px;
  border: 1px solid var(--line);
  background: rgba(210, 220, 226, 0.025);
}

.rec-top {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 12px;
}

.rec-symbol {
  font-family: var(--font-mono);
  font-size: 13px;
  font-weight: 600;
  letter-spacing: 0.08em;
}

.rec-score {
  font-family: var(--font-mono);
  font-size: 15px;
  color: var(--lime);
}

.rec-meta {
  margin: 0;
  font-family: var(--font-mono);
  font-size: 8.5px;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--steel);
}

.rec-stats {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin: 0;
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.04em;
  color: var(--muted);
}

.chip {
  padding: 1px 7px;
  border: 1px solid rgba(204, 254, 9, 0.4);
  border-radius: 999px;
  font-size: 8px;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--lime);
}

.rec-rationale {
  margin: 0;
  font-size: 11.5px;
  line-height: 1.55;
  color: var(--muted);
}

/* ---------- learning ---------- */

.learning-list {
  margin-top: 16px;
  border-top: 1px solid var(--line);
}

.learning-item {
  border-bottom: 1px solid var(--line);
}

.learning-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
  width: 100%;
  padding: 13px 0;
  border: 0;
  background: transparent;
  color: var(--ink);
  text-align: left;
  cursor: pointer;
}

.learning-title {
  display: block;
  font-size: 13px;
  font-weight: 600;
  letter-spacing: -0.01em;
  transition: color 0.2s ease;
}

.learning-row.active .learning-title,
.learning-row:hover .learning-title {
  color: var(--lime);
}

.learning-sub {
  display: block;
  margin-top: 4px;
  font-size: 11px;
  line-height: 1.5;
  color: var(--faint);
}

.learning-side {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-shrink: 0;
}

.learning-score {
  font-family: var(--font-mono);
  font-size: 9.5px;
  letter-spacing: 0.06em;
  color: var(--faint);
}

.chevron {
  font-family: var(--font-mono);
  font-size: 12px;
  color: var(--faint);
  transition: transform 0.2s ease;
}

.chevron.open {
  transform: rotate(180deg);
  color: var(--lime);
}

.lesson {
  padding: 0 0 18px;
}

.lesson p {
  margin: 0 0 10px;
  font-size: 12px;
  line-height: 1.65;
  color: var(--muted);
}

.quiz {
  display: flex;
  flex-direction: column;
  gap: 22px;
  margin-top: 18px;
  padding-top: 18px;
  border-top: 1px solid var(--line);
}

.quiz-prompt {
  display: flex;
  align-items: baseline;
  gap: 8px;
  margin: 0 0 10px;
  font-size: 12.5px;
  font-weight: 600;
  line-height: 1.4;
}

.quiz-index {
  font-family: var(--font-mono);
  font-size: 9px;
  color: var(--lime);
}

.option-list {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.option {
  display: flex;
  align-items: center;
  gap: 10px;
  width: 100%;
  padding: 9px 11px;
  border: 1px solid var(--line);
  background: transparent;
  color: var(--muted);
  font-family: var(--font-sans);
  font-size: 11.5px;
  line-height: 1.4;
  text-align: left;
  cursor: pointer;
  transition: border-color 0.18s ease, color 0.18s ease, background 0.18s ease;
}

.option:hover {
  border-color: var(--line-strong);
  color: var(--ink);
}

.option.selected {
  border-color: var(--lime);
  background: rgba(204, 254, 9, 0.05);
  color: var(--ink);
}

.option-mark {
  display: grid;
  place-items: center;
  width: 17px;
  height: 17px;
  flex-shrink: 0;
  border: 1px solid var(--line-strong);
  font-family: var(--font-mono);
  font-size: 8.5px;
  color: var(--faint);
}

.option.selected .option-mark {
  border-color: var(--lime);
  background: var(--lime);
  color: var(--lime-ink);
}

.quiz-actions {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
}

.quiz-result {
  padding: 14px;
  border: 1px solid var(--line);
  background: rgba(4, 5, 5, 0.5);
}

.quiz-result-head {
  display: flex;
  align-items: baseline;
  flex-wrap: wrap;
  gap: 12px;
}

.quiz-score {
  font-family: var(--font-mono);
  font-size: 1.5rem;
  letter-spacing: -0.02em;
}

.quiz-score.pass {
  color: var(--lime);
}

.quiz-score.fail {
  color: var(--rose);
}

.quiz-verdict {
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--faint);
}

.feedback-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin: 14px 0;
  padding: 0;
  list-style: none;
}

.feedback {
  display: grid;
  grid-template-columns: 15px minmax(0, 1fr);
  gap: 8px;
  font-size: 11.5px;
  line-height: 1.5;
  color: var(--muted);
}

.feedback b {
  display: block;
  margin-bottom: 2px;
  color: var(--ink);
  font-weight: 600;
}

.feedback-mark {
  font-family: var(--font-mono);
  line-height: 1.4;
}

.feedback.correct .feedback-mark {
  color: var(--lime);
}

.feedback.incorrect .feedback-mark {
  color: var(--rose);
}

.feedback-text {
  display: block;
}

@media (max-width: 1080px) {
  .dash-grid {
    grid-template-columns: 1fr;
  }

  .holding-form {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .holding-search {
    grid-column: 1 / -1;
  }

  .holding-form .btn-lime {
    grid-column: 1 / -1;
    justify-self: start;
  }
}

@media (max-width: 900px) {
  .dash-head {
    align-items: flex-start;
  }

  .dash-head-actions {
    align-items: flex-start;
  }
}

@media (max-width: 620px) {
  .holding-form {
    grid-template-columns: 1fr;
  }

  .risk-stats {
    grid-template-columns: 1fr;
  }

  .sector-row {
    grid-template-columns: 86px minmax(0, 1fr) 42px;
  }

  .data-table {
    font-size: 11.5px;
  }

  .rec-grid {
    grid-template-columns: 1fr;
  }

  .quiz-actions {
    align-items: stretch;
  }

  .quiz-actions .btn-lime {
    width: 100%;
  }
}

/* ---------- beginner mode glossary terms ---------- */

.brand-tag {
  display: block;
  margin-top: 3px;
  font-family: var(--font-mono);
  font-size: 7.5px;
  font-weight: 400;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: var(--faint);
}

.term {
  position: relative;
  border-bottom: 1px dotted rgba(204, 254, 9, 0.55);
  cursor: help;
  outline: none;
}

.term-tip {
  position: absolute;
  left: 0;
  bottom: calc(100% + 9px);
  z-index: 40;
  width: max-content;
  max-width: 260px;
  padding: 9px 11px;
  border: 1px solid var(--line-strong);
  background: #0b0f0f;
  box-shadow: 0 14px 34px rgba(0, 0, 0, 0.55);
  font-family: var(--font-sans);
  font-size: 11px;
  font-weight: 400;
  line-height: 1.55;
  letter-spacing: 0;
  text-transform: none;
  color: var(--muted);
  opacity: 0;
  visibility: hidden;
  transform: translateY(4px);
  transition: opacity 0.16s ease, transform 0.16s ease;
}

.term:hover .term-tip,
.term:focus .term-tip,
.term:focus-within .term-tip {
  opacity: 1;
  visibility: visible;
  transform: translateY(0);
}

/* ---------- segmented workspace shell ---------- */

.workspace-shell {
  padding-top: 34px;
}

.workspace {
  display: grid;
  grid-template-columns: 296px minmax(0, 1fr);
  gap: 26px;
  align-items: start;
}

.ws-rail {
  position: sticky;
  top: 84px;
  display: flex;
  flex-direction: column;
  border: 1px solid var(--line);
  background: rgba(10, 13, 13, 0.72);
  backdrop-filter: blur(6px);
}

.ws-rail-head {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 10px;
  padding: 13px 15px;
  border-bottom: 1px solid var(--line);
}

.ws-rail-kicker {
  font-family: var(--font-mono);
  font-size: 8px;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: var(--faint);
}

.ws-rail-count {
  font-family: var(--font-mono);
  font-size: 8px;
  letter-spacing: 0.1em;
  color: var(--lime);
}

.ws-segments {
  display: flex;
  flex-direction: column;
}

.ws-segment {
  display: grid;
  grid-template-columns: 26px minmax(0, 1fr) 14px;
  align-items: start;
  gap: 10px;
  padding: 14px 15px;
  border: 0;
  border-bottom: 1px solid var(--line);
  background: transparent;
  color: var(--ink);
  text-align: left;
  cursor: pointer;
  transition: background 0.18s ease, color 0.18s ease;
}

.ws-segment:last-child {
  border-bottom: 0;
}

.ws-segment:hover {
  background: rgba(210, 220, 226, 0.03);
}

.ws-segment.active {
  background: rgba(204, 254, 9, 0.05);
}

.ws-segment-index {
  font-family: var(--font-mono);
  font-size: 9px;
  color: var(--faint);
  padding-top: 2px;
}

.ws-segment.active .ws-segment-index {
  color: var(--lime);
}

.ws-segment-label {
  display: block;
  font-size: 12.5px;
  font-weight: 600;
  letter-spacing: -0.01em;
  transition: color 0.18s ease;
}

.ws-segment.active .ws-segment-label,
.ws-segment:hover .ws-segment-label {
  color: var(--lime);
}

.ws-segment-title {
  display: block;
  margin-top: 4px;
  font-size: 10.5px;
  line-height: 1.5;
  color: var(--faint);
}

.ws-segment-arrow {
  font-family: var(--font-mono);
  font-size: 12px;
  color: var(--faint);
  text-align: right;
}

.ws-segment.active .ws-segment-arrow {
  color: var(--lime);
}

.ws-rail-account {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  padding: 13px 15px;
  border-top: 1px solid var(--line);
}

.ws-account-copy {
  display: flex;
  flex-direction: column;
  gap: 3px;
  min-width: 0;
}

.ws-account-name {
  font-size: 12px;
  font-weight: 600;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.ws-account-meta {
  font-family: var(--font-mono);
  font-size: 8px;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--faint);
}

.ws-main {
  display: flex;
  flex-direction: column;
  gap: 22px;
  min-width: 0;
}

.ws-head {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 24px;
}

.ws-head .hero-copy {
  max-width: 56ch;
}

.ws-head-actions {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 10px;
  flex-shrink: 0;
}

.ws-tabs {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  padding-bottom: 16px;
  border-bottom: 1px solid var(--line);
}

.ws-tab {
  padding: 7px 13px;
  border: 1px solid var(--line);
  background: transparent;
  color: var(--muted);
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  cursor: pointer;
  transition: border-color 0.18s ease, color 0.18s ease, background 0.18s ease;
}

.ws-tab:hover {
  border-color: var(--line-strong);
  color: var(--ink);
}

.ws-tab.active {
  border-color: var(--lime);
  background: rgba(204, 254, 9, 0.08);
  color: var(--lime);
}

.ws-body {
  min-width: 0;
}

.panel-stack {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

/* ---------- overview ---------- */

.overview-hero {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 24px;
}

.overview-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  flex-shrink: 0;
}

.overview-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 20px;
}

.jump-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(215px, 1fr));
  gap: 12px;
}

.jump-card {
  display: flex;
  flex-direction: column;
  gap: 8px;
  padding: 16px;
  border: 1px solid var(--line);
  background: rgba(210, 220, 226, 0.02);
  color: var(--ink);
  text-align: left;
  cursor: pointer;
  transition: border-color 0.18s ease, background 0.18s ease,
    transform 0.18s ease;
}

.jump-card:hover {
  border-color: rgba(204, 254, 9, 0.45);
  background: rgba(204, 254, 9, 0.04);
  transform: translateY(-2px);
}

.jump-kicker {
  font-family: var(--font-mono);
  font-size: 8px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--lime);
}

.jump-title {
  font-size: 13px;
  font-weight: 600;
  line-height: 1.4;
  letter-spacing: -0.01em;
}

.jump-meta {
  margin-top: auto;
  font-family: var(--font-mono);
  font-size: 8.5px;
  letter-spacing: 0.06em;
  color: var(--faint);
}

/* ---------- health score ---------- */

.health {
  display: flex;
  flex-direction: column;
  gap: 18px;
  margin-top: 4px;
}

.health-top {
  display: flex;
  align-items: center;
  gap: 20px;
}

.health-ring {
  position: relative;
  display: grid;
  place-items: center;
  width: 96px;
  height: 96px;
  flex-shrink: 0;
  border-radius: 50%;
  background: conic-gradient(
    var(--lime) calc(var(--score) * 1%),
    rgba(210, 220, 226, 0.12) 0
  );
}

.health-ring::before {
  content: "";
  position: absolute;
  inset: 8px;
  border-radius: 50%;
  background: #080b0b;
}

.health-ring span {
  position: relative;
  font-family: var(--font-mono);
  font-size: 24px;
  letter-spacing: -0.03em;
  color: var(--ink);
}

.health-copy {
  display: flex;
  flex-direction: column;
  gap: 7px;
  min-width: 0;
}

.health-grade {
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--lime);
}

.health-copy p {
  margin: 0;
  font-size: 12px;
  line-height: 1.6;
  color: var(--muted);
}

.health-components {
  display: flex;
  flex-direction: column;
  gap: 11px;
  padding-top: 16px;
  border-top: 1px solid var(--line);
}

.health-row {
  display: grid;
  grid-template-columns: 108px minmax(0, 1fr) 30px;
  align-items: center;
  gap: 12px;
}

.health-label {
  font-family: var(--font-mono);
  font-size: 8.5px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--steel);
}

.health-detail {
  grid-column: 1 / -1;
  font-size: 10.5px;
  line-height: 1.5;
  color: var(--faint);
}

.health-compact .health-ring {
  width: 76px;
  height: 76px;
}

.health-compact .health-ring span {
  font-size: 19px;
}

.tip-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin: 0;
  padding: 0;
  list-style: none;
}

.tip-list li {
  position: relative;
  padding-left: 15px;
  font-size: 11.5px;
  line-height: 1.55;
  color: var(--muted);
}

.tip-list li::before {
  content: "â†’";
  position: absolute;
  left: 0;
  font-family: var(--font-mono);
  color: var(--lime);
}

.bar-fill.warn {
  background: var(--rose);
}

/* ---------- mini stats & chips ---------- */

.mini-stats {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
  gap: 14px 22px;
  margin: 16px 0 0;
  padding: 16px 0 0;
  border-top: 1px solid var(--line);
}

.mini-stats dt {
  font-family: var(--font-mono);
  font-size: 8px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--faint);
}

.mini-stats dd {
  margin: 5px 0 0;
  font-size: 13px;
  color: var(--ink);
}

.chip-warn {
  border-color: rgba(255, 143, 143, 0.45);
  color: var(--rose);
}

.mono-tag.warn {
  color: var(--rose);
}

/* ---------- sparkline ---------- */

.sparkline {
  display: block;
  width: 100%;
  height: auto;
  overflow: visible;
}

.sparkline.up {
  color: var(--lime);
}

.sparkline.down {
  color: var(--rose);
}

.spark-empty {
  font-family: var(--font-mono);
  color: var(--faint);
}

/* ---------- watchlist ---------- */

.watch-form {
  margin-top: 14px;
  max-width: 420px;
}

/* ---------- journal ---------- */

.journal-list {
  display: flex;
  flex-direction: column;
  margin: 16px 0 0;
  padding: 0;
  list-style: none;
  border-top: 1px solid var(--line);
}

.journal-row {
  display: grid;
  grid-template-columns: 22px minmax(0, 1fr);
  gap: 12px;
  padding: 13px 0;
  border-bottom: 1px solid var(--line);
}

.journal-mark {
  display: grid;
  place-items: center;
  width: 20px;
  height: 20px;
  border: 1px solid var(--line-strong);
  font-family: var(--font-mono);
  font-size: 11px;
  color: var(--faint);
}

.journal-row.buy .journal-mark {
  border-color: rgba(204, 254, 9, 0.5);
  color: var(--lime);
}

.journal-row.remove .journal-mark {
  border-color: rgba(255, 143, 143, 0.5);
  color: var(--rose);
}

.journal-main {
  display: flex;
  flex-direction: column;
  gap: 4px;
  min-width: 0;
}

.journal-title {
  font-size: 12.5px;
  color: var(--ink);
}

.journal-sub {
  font-family: var(--font-mono);
  font-size: 8.5px;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--faint);
}

.journal-note {
  margin-top: 3px;
  font-size: 11.5px;
  line-height: 1.55;
  color: var(--muted);
  font-style: italic;
}

/* ---------- explorer ---------- */

.chip-cloud {
  display: flex;
  flex-wrap: wrap;
  gap: 7px;
  margin-top: 16px;
}

.stock-chip {
  padding: 6px 11px;
  border: 1px solid var(--line);
  background: transparent;
  color: var(--steel);
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.08em;
  cursor: pointer;
  transition: border-color 0.16s ease, color 0.16s ease;
}

.stock-chip:hover {
  border-color: var(--lime);
  color: var(--lime);
}

.explorer-card {
  display: flex;
  flex-direction: column;
  gap: 16px;
  margin-top: 18px;
  padding: 18px;
  border: 1px solid var(--line);
  background: rgba(210, 220, 226, 0.02);
}

.explorer-head {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 20px;
}

.explorer-symbol {
  display: block;
  font-family: var(--font-mono);
  font-size: 16px;
  font-weight: 600;
  letter-spacing: 0.06em;
}

.explorer-company {
  margin: 4px 0 5px;
  font-size: 12.5px;
  color: var(--muted);
}

.explorer-price {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 4px;
}

.explorer-close {
  font-family: var(--font-mono);
  font-size: 20px;
  letter-spacing: -0.02em;
}

.explorer-chart {
  padding: 12px 0;
  border-top: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
}

.explorer-actions {
  display: flex;
  align-items: center;
  gap: 14px;
  flex-wrap: wrap;
}

/* ---------- history ---------- */

.history-picker {
  display: flex;
  align-items: flex-end;
  gap: 14px;
  flex-wrap: wrap;
  margin-top: 14px;
}

.history-picker .field {
  flex: 1 1 280px;
}

.history-head {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 20px;
  margin-top: 20px;
}

.history-figures {
  display: flex;
  align-items: baseline;
  gap: 12px;
  font-family: var(--font-mono);
  font-size: 15px;
}

.history-chart {
  margin-top: 12px;
}

/* ---------- compare ---------- */

.compare-controls {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 18px;
  flex-wrap: wrap;
  margin-top: 14px;
}

.compare-controls .field {
  flex: 1 1 280px;
}

.compare-chips {
  display: flex;
  flex-wrap: wrap;
  gap: 7px;
  padding-top: 22px;
}

.compare-chip {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 6px 8px 6px 11px;
  border: 1px solid rgba(204, 254, 9, 0.4);
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.08em;
  color: var(--lime);
}

.compare-chip button {
  border: 0;
  background: transparent;
  color: var(--lime);
  font-size: 13px;
  line-height: 1;
  cursor: pointer;
  opacity: 0.7;
}

.compare-chip button:hover {
  opacity: 1;
}

.compare-table {
  margin-top: 20px;
}

.corr-block {
  margin-top: 22px;
  padding-top: 18px;
  border-top: 1px solid var(--line);
}

.block-title {
  margin: 0 0 12px;
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--steel);
}

.corr-table {
  width: 100%;
  border-collapse: collapse;
  font-family: var(--font-mono);
  font-size: 11px;
}

.corr-table th,
.corr-table td {
  padding: 9px 10px;
  border: 1px solid var(--line);
  text-align: center;
  color: var(--muted);
}

.corr-table th {
  font-size: 8.5px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--faint);
}

.corr-table td.corr-high {
  color: var(--rose);
}

.corr-table td.corr-low {
  color: var(--lime);
}

.corr-table td.corr-mid {
  color: var(--steel);
}

/* ---------- explain block ---------- */

.rec-grid-wide {
  margin-top: 18px;
}

.rec-action {
  align-self: flex-start;
  margin-top: 4px;
}

.explain-block {
  margin-top: 22px;
  padding: 18px;
  border: 1px solid rgba(204, 254, 9, 0.28);
  background: rgba(204, 254, 9, 0.03);
}

.explain-head {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 16px;
}

.explain-title {
  font-size: 14px;
  font-weight: 600;
  letter-spacing: -0.01em;
}

.explain-list {
  display: flex;
  flex-direction: column;
  margin: 16px 0;
  padding: 0;
  list-style: none;
  border-top: 1px solid var(--line);
}

.explain-row {
  display: grid;
  grid-template-columns: 128px 92px minmax(0, 1fr);
  align-items: baseline;
  gap: 12px;
  padding: 10px 0;
  border-bottom: 1px solid var(--line);
}

.explain-label {
  font-family: var(--font-mono);
  font-size: 8.5px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--steel);
}

.explain-value {
  font-family: var(--font-mono);
  font-size: 11.5px;
  color: var(--lime);
}

.explain-detail {
  font-size: 11px;
  line-height: 1.5;
  color: var(--muted);
}

.explain-rationale {
  margin: 0;
  font-size: 12px;
  line-height: 1.6;
  color: var(--muted);
}

/* ---------- simulator ---------- */

.sim-add {
  margin-top: 14px;
  max-width: 420px;
}

.sim-rows {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-top: 16px;
}

.sim-row {
  display: grid;
  grid-template-columns: 74px minmax(0, 1fr) 30px;
  align-items: center;
  gap: 12px;
}

.sim-row .input-line {
  max-width: 220px;
}

.sim-actions {
  display: flex;
  align-items: center;
  gap: 16px;
  flex-wrap: wrap;
  margin-top: 18px;
}

.sim-deltas {
  display: flex;
  flex-wrap: wrap;
  gap: 10px 20px;
  margin-top: 16px;
}

.sim-deltas .panel-note {
  margin: 0;
}

.sim-deltas span.up {
  color: var(--lime);
}

.sim-deltas span.down {
  color: var(--rose);
}

.warn-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin: 16px 0 0;
  padding: 0;
  list-style: none;
}

.warn-list li {
  position: relative;
  padding-left: 18px;
  font-size: 11.5px;
  line-height: 1.55;
  color: var(--rose);
}

.warn-list li::before {
  content: "!";
  position: absolute;
  left: 0;
  font-family: var(--font-mono);
  font-weight: 600;
}

/* ---------- settings & toggle ---------- */

.setting-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
  padding: 16px 0;
  border-bottom: 1px solid var(--line);
}

.setting-row:last-child {
  border-bottom: 0;
  padding-bottom: 0;
}

.setting-title {
  display: block;
  font-size: 13px;
  font-weight: 600;
  letter-spacing: -0.01em;
}

.setting-row .panel-note {
  margin: 5px 0 0;
  max-width: 52ch;
}

.toggle {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 5px 10px 5px 6px;
  border: 1px solid var(--line-strong);
  background: transparent;
  color: var(--faint);
  font-family: var(--font-mono);
  font-size: 8px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  cursor: pointer;
  transition: border-color 0.18s ease, color 0.18s ease;
}

.toggle:hover {
  border-color: var(--lime);
  color: var(--lime);
}

.toggle-knob {
  width: 12px;
  height: 12px;
  border-radius: 50%;
  background: var(--faint);
  transition: background 0.18s ease, box-shadow 0.18s ease;
}

.toggle.on {
  border-color: rgba(204, 254, 9, 0.55);
  color: var(--lime);
}

.toggle.on .toggle-knob {
  background: var(--lime);
  box-shadow: 0 0 0 3px rgba(204, 254, 9, 0.16);
}

.toggle-label {
  line-height: 1;
}

/* ---------- responsive ---------- */

@media (max-width: 1080px) {
  .workspace {
    grid-template-columns: 1fr;
  }

  .ws-rail {
    position: static;
  }

  .ws-segments {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  }

  .ws-segment {
    border-right: 1px solid var(--line);
  }
}

@media (max-width: 720px) {
  .ws-head {
    flex-direction: column;
  }

  .ws-head-actions {
    align-items: flex-start;
  }

  .overview-hero {
    flex-direction: column;
  }

  .health-top {
    flex-direction: column;
    align-items: flex-start;
  }

  .explain-row {
    grid-template-columns: 1fr;
    gap: 4px;
  }

  .health-row {
    grid-template-columns: 92px minmax(0, 1fr) 26px;
  }
}

@media (max-width: 520px) {
  .sim-row {
    grid-template-columns: 60px minmax(0, 1fr) 26px;
  }

  .history-head,
  .explorer-head {
    flex-direction: column;
  }

  .explorer-price,
  .history-figures {
    align-items: flex-start;
  }
}
```

---

## `src\utils.js`

```javascript
import { appConfig } from "./config";

export function formatCurrency(value, currency = appConfig.currency) {
  const amount = Number(value);
  if (!Number.isFinite(amount) || amount <= 0) return "â€”";
  return (
    currency +
    new Intl.NumberFormat("en-IN", { maximumFractionDigits: 0 }).format(amount)
  );
}

export function formatCompact(value, currency = appConfig.currency) {
  const amount = Number(value);
  if (!Number.isFinite(amount) || amount <= 0) return "â€”";
  return (
    currency +
    new Intl.NumberFormat("en-IN", {
      notation: "compact",
      maximumFractionDigits: 1,
    }).format(amount)
  );
}

export function formatMarket(value) {
  if (value === null || value === undefined || value === "") return "â€”";
  const amount = Number(value);
  if (!Number.isFinite(amount)) return "â€”";
  return new Intl.NumberFormat("en-US", {
    style: "currency",
    currency: "USD",
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  }).format(amount);
}

export function formatPercent(value, digits = 2) {
  if (value === null || value === undefined || value === "") return "â€”";
  const amount = Number(value);
  if (!Number.isFinite(amount)) return "â€”";
  return `${amount.toFixed(digits)}%`;
}

export function formatSignedPercent(value, digits = 2) {
  if (value === null || value === undefined || value === "") return "â€”";
  const amount = Number(value);
  if (!Number.isFinite(amount)) return "â€”";
  return `${amount > 0 ? "+" : ""}${amount.toFixed(digits)}%`;
}

export function formatQuantity(value) {
  if (value === null || value === undefined || value === "") return "â€”";
  const amount = Number(value);
  if (!Number.isFinite(amount)) return "â€”";
  return new Intl.NumberFormat("en-US", { maximumFractionDigits: 4 }).format(
    amount
  );
}
```

---

## `src\workspace.js`

```javascript
export const SEGMENTS = [
  {
    id: "workspace",
    index: "01",
    label: "My workspace",
    title: "Your complete investment overview.",
    description:
      "Holdings, watchlist and the health of your portfolio in one place.",
    items: [
      { id: "overview", label: "Dashboard" },
      { id: "portfolio", label: "My Portfolio" },
      { id: "watchlist", label: "Watchlist" },
    ],
  },
  {
    id: "market",
    index: "02",
    label: "Market intelligence",
    title: "Explore and understand stock market data.",
    description:
      "Search 2017 history, study one company deeply, or compare several side by side.",
    items: [
      { id: "explorer", label: "Stock Explorer" },
      { id: "history", label: "Historical Analysis" },
      { id: "compare", label: "Stock Comparison" },
    ],
  },
  {
    id: "insights",
    index: "03",
    label: "Smart insights",
    title: "Understand risks and discover explainable insights.",
    description:
      "Health scoring, risk alerts, explainable recommendations and what-if simulation.",
    items: [
      { id: "alerts", label: "Risk Alerts" },
      { id: "recommendations", label: "Smart Recommendations" },
      { id: "diversification", label: "Diversification" },
      { id: "tokenizer", label: "Text Tokenizer" },
      { id: "random-forest-code", label: "Random Forest Code" },
      { id: "quant-finance-code", label: "Quant Finance Code" },
      { id: "simulator", label: "What-If Simulator" },
    ],
  },
  {
    id: "learning",
    index: "04",
    label: "Learning centre",
    title: "Learn investing step by step.",
    description:
      "Short lessons, plain-language definitions and graded quizzes with saved best scores.",
    items: [
      { id: "basics", label: "Stock Basics" },
      { id: "lessons", label: "Interactive Lessons" },
      { id: "quizzes", label: "Quizzes" },
      { id: "progress", label: "Progress" },
    ],
  },
  {
    id: "account",
    index: "05",
    label: "Reports & account",
    title: "Track progress and manage your account.",
    description:
      "Portfolio reports, your risk profile questionnaire, settings and sign out.",
    items: [
      { id: "report", label: "Portfolio Reports" },
      { id: "profile", label: "My Profile" },
      { id: "settings", label: "Settings" },
    ],
  },
];

export function findSegment(view) {
  for (const segment of SEGMENTS) {
    const item = segment.items.find((entry) => entry.id === view);
    if (item) return { segment, item };
  }
  return { segment: SEGMENTS[0], item: SEGMENTS[0].items[0] };
}
```

---

## `tests\conftest.py`

```python
import os
import tempfile
from pathlib import Path

TEST_DB = Path(tempfile.mkdtemp(prefix="stocksage-test-")) / "test.db"
os.environ["STOCKSAGE_DB"] = str(TEST_DB)

import pytest
from fastapi.testclient import TestClient

from backend.app import app
from backend import database
from backend.services import stock_service


@pytest.fixture(scope="session")
def client():
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture(scope="session", autouse=True)
def seed_stocks(client):
    with database.get_conn() as connection:
        connection.executemany(
            "INSERT OR REPLACE INTO stocks (symbol, company_name, sector)"
            " VALUES (?, ?, ?)",
            [
                ("AAPL", "Apple Inc.", "Technology"),
                ("MSFT", "Microsoft Corporation", "Technology"),
                ("JPM", "JPMorgan Chase & Co.", "Financials"),
                ("XOM", "Exxon Mobil Corporation", "Energy"),
            ],
        )
        connection.executemany(
            "INSERT OR REPLACE INTO price_history"
            " (symbol, date, open, high, low, close, volume)"
            " VALUES (?, ?, ?, ?, ?, ?, ?)",
            [
                ("AAPL", "2017-12-25", 158.0, 160.5, 157.5, 160.0, 800000),
                ("AAPL", "2017-12-26", 160.0, 162.5, 159.5, 162.0, 850000),
                ("AAPL", "2017-12-27", 162.0, 163.0, 160.5, 161.0, 900000),
                ("AAPL", "2017-12-28", 161.0, 168.5, 160.8, 168.0, 950000),
                ("AAPL", "2017-12-29", 169.0, 170.5, 168.8, 170.0, 1000000),
                ("MSFT", "2017-12-25", 69.0, 70.5, 68.5, 70.0, 700000),
                ("MSFT", "2017-12-26", 70.0, 71.5, 69.8, 71.0, 720000),
                ("MSFT", "2017-12-27", 71.0, 71.2, 70.0, 70.5, 740000),
                ("MSFT", "2017-12-28", 70.5, 74.2, 70.3, 74.0, 780000),
                ("MSFT", "2017-12-29", 75.0, 76.0, 74.5, 75.0, 900000),
                ("XOM", "2017-12-25", 79.8, 80.2, 79.6, 80.0, 600000),
                ("XOM", "2017-12-26", 80.0, 80.4, 79.9, 80.2, 610000),
                ("XOM", "2017-12-27", 80.2, 80.3, 79.8, 80.1, 620000),
                ("XOM", "2017-12-28", 80.1, 80.6, 80.0, 80.4, 630000),
                ("XOM", "2017-12-29", 80.4, 80.7, 80.3, 80.5, 640000),
            ],
        )
    stock_service.refresh()
    yield
```

---

## `tests\test_auth.py`

```python
from uuid import uuid4


def register(client, password="StrongPass123"):
    email = f"user-{uuid4().hex[:10]}@example.com"
    response = client.post(
        "/api/register",
        json={
            "name": "Test Investor",
            "email": email,
            "password": password,
            "family_income": 1200000,
            "account_balance": 100000,
            "used_platform": True,
        },
    )
    return email, password, response


def test_health_identifies_investiq(client):
    body = client.get("/api/health").json()
    assert body["status"] == "ok"
    assert body["service"] == "InvestIQ"


def test_register_success(client):
    email, _, response = register(client)
    assert response.status_code == 201
    body = response.json()
    assert body["email"] == email
    assert body["name"] == "Test Investor"
    assert body["used_platform"] is True
    assert "password_hash" not in body

    me = client.get("/api/me")
    assert me.status_code == 200
    assert me.json()["email"] == email


def test_register_duplicate_email(client):
    email, password, first = register(client)
    assert first.status_code == 201

    second = client.post(
        "/api/register",
        json={
            "name": "Second Investor",
            "email": email.upper(),
            "password": password,
            "family_income": 900000,
            "account_balance": 50000,
            "used_platform": False,
        },
    )
    assert second.status_code == 409


def test_register_validation(client):
    short_password = client.post(
        "/api/register",
        json={
            "name": "Test Investor",
            "email": "short@example.com",
            "password": "abc",
            "family_income": 100000,
            "account_balance": 10000,
        },
    )
    assert short_password.status_code == 422

    negative_income = client.post(
        "/api/register",
        json={
            "name": "Test Investor",
            "email": "negative@example.com",
            "password": "StrongPass123",
            "family_income": -5,
            "account_balance": 10000,
        },
    )
    assert negative_income.status_code == 422


def test_login_and_logout(client):
    email, password, _ = register(client)

    client.post("/api/logout")
    assert client.get("/api/me").status_code == 401

    wrong = client.post(
        "/api/login", json={"email": email, "password": "WrongPass123"}
    )
    assert wrong.status_code == 401

    correct = client.post(
        "/api/login", json={"email": email, "password": password}
    )
    assert correct.status_code == 200
    assert client.get("/api/me").status_code == 200

    logout = client.post("/api/logout")
    assert logout.status_code == 200
    assert client.get("/api/me").status_code == 401


def test_login_rejects_overlong_password(client):
    response = client.post(
        "/api/login", json={"email": "someone@example.com", "password": "x" * 73}
    )
    assert response.status_code == 422


def test_update_experience_level(client):
    register(client)

    updated = client.patch(
        "/api/me", json={"experience_level": "advanced"}
    )
    assert updated.status_code == 200
    assert updated.json()["experience_level"] == "advanced"
    assert client.get("/api/me").json()["experience_level"] == "advanced"

    invalid = client.patch("/api/me", json={"experience_level": "expert"})
    assert invalid.status_code == 422

    client.cookies.clear()
    assert client.patch(
        "/api/me", json={"experience_level": "beginner"}
    ).status_code == 401
```

---

## `tests\test_explain_compare.py`

```python
from uuid import uuid4


def register_user(client):
    email = f"explain-{uuid4().hex[:10]}@example.com"
    response = client.post(
        "/api/register",
        json={
            "name": "Explain Investor",
            "email": email,
            "password": "StrongPass123",
            "family_income": 800000,
            "account_balance": 30000,
            "used_platform": True,
        },
    )
    assert response.status_code == 201
    return email


def test_explain_requires_auth(client):
    client.cookies.clear()
    assert client.get("/api/recommendations/explain/AAPL").status_code == 401


def test_explain_recommendation(client):
    register_user(client)
    client.patch("/api/me", json={"risk_profile": "aggressive"})

    response = client.get("/api/recommendations/explain/AAPL")
    assert response.status_code == 200
    body = response.json()

    assert body["symbol"] == "AAPL"
    assert body["profile"] == "aggressive"
    assert body["volatility_cap"] is None
    assert body["eligible"] is True
    assert body["rank"] is not None
    assert body["total_candidates"] == 3
    assert body["rationale"]
    assert len(body["breakdown"]) == 6

    keys = [item["key"] for item in body["breakdown"]]
    assert keys == ["return", "volatility", "ratio", "profile", "sector", "holding"]

    ratio = next(item for item in body["breakdown"] if item["key"] == "ratio")
    assert "divided by" in ratio["detail"]


def test_explain_respects_profile_cap(client):
    register_user(client)
    client.patch("/api/me", json={"risk_profile": "conservative"})

    body = client.get("/api/recommendations/explain/AAPL").json()
    assert body["eligible"] is False
    assert body["rank"] is None
    assert "exceeds the 25% cap" in body["rationale"]


def test_explain_unknown_symbol(client):
    register_user(client)
    assert client.get("/api/recommendations/explain/ZZZZ").status_code == 404


def test_compare_two_stocks(client):
    register_user(client)
    response = client.get("/api/stocks/compare", params={"symbols": "aapl,MSFT"})
    assert response.status_code == 200
    body = response.json()

    assert body["symbols"] == ["AAPL", "MSFT"]
    assert [item["symbol"] for item in body["metrics"]] == ["AAPL", "MSFT"]
    assert body["aligned_days"] == 4

    aapl = body["metrics"][0]
    assert aapl["first_close"] == 160.0
    assert aapl["latest_close"] == 170.0
    assert aapl["period_return_percent"] == 6.25
    assert aapl["volatility_percent"] > 0
    assert aapl["max_drawdown_percent"] is not None
    assert aapl["best_day_percent"] > 0
    assert aapl["worst_day_percent"] < 0

    matrix = body["correlation"]["matrix"]
    assert len(matrix) == 2
    assert matrix[0][0] == 1.0
    assert matrix[1][1] == 1.0
    assert matrix[0][1] == matrix[1][0]


def test_compare_validation(client):
    register_user(client)
    assert (
        client.get("/api/stocks/compare", params={"symbols": "AAPL"}).status_code
        == 422
    )
    assert (
        client.get("/api/stocks/compare", params={"symbols": "AAPL,ZZZZ"}).status_code
        == 422
    )


def test_stock_history(client):
    register_user(client)
    response = client.get("/api/stocks/AAPL/history")
    assert response.status_code == 200
    body = response.json()
    assert body["count"] == 5
    assert body["history"][0]["date"] == "2017-12-25"
    assert body["history"][-1]["date"] == "2017-12-29"
    assert body["history"][-1]["close"] == 170.0

    limited = client.get("/api/stocks/AAPL/history", params={"limit": 10}).json()
    assert limited["count"] == 5

    assert client.get("/api/stocks/ZZZZ/history").status_code == 404
```

---

## `tests\test_importer.py`

```python
from backend import config, database
from backend.utils import importer


def test_import_real_dataset(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DB_PATH", tmp_path / "import.db")
    database.init_db()

    summary = importer.run_import()

    assert summary["stocks"] == 31
    assert summary["processed"] > 7000
    assert summary["skipped_blank"] > 0
    assert summary["duplicates"] == 0

    with database.get_conn() as connection:
        symbols = connection.execute(
            "SELECT COUNT(*) AS total FROM stocks"
        ).fetchone()["total"]
        prices = connection.execute(
            "SELECT COUNT(*) AS total FROM price_history"
        ).fetchone()["total"]
        invalid = connection.execute(
            "SELECT COUNT(*) AS total FROM price_history WHERE close <= 0"
        ).fetchone()["total"]

    assert symbols == 31
    assert prices == summary["processed"]
    assert invalid == 0
```

---

## `tests\test_insights.py`

```python
from uuid import uuid4


def register_user(client, name="Insights Investor"):
    email = f"insights-{uuid4().hex[:10]}@example.com"
    response = client.post(
        "/api/register",
        json={
            "name": name,
            "email": email,
            "password": "StrongPass123",
            "family_income": 1000000,
            "account_balance": 50000,
            "used_platform": True,
        },
    )
    assert response.status_code == 201
    return email


def add_holding(client, symbol, quantity, price):
    response = client.post(
        "/api/holdings",
        json={
            "symbol": symbol,
            "quantity": quantity,
            "purchase_price": price,
            "purchase_date": "2017-06-01",
        },
    )
    assert response.status_code == 201


def test_insights_require_auth(client):
    client.cookies.clear()
    assert client.get("/api/insights/health").status_code == 401
    assert client.get("/api/insights/data-quality").status_code == 401
    assert client.get("/api/risk-profile/questions").status_code == 401


def test_health_without_holdings(client):
    register_user(client)
    body = client.get("/api/insights/health").json()
    assert body["score"] == 0
    assert body["grade"] == "â€”"
    assert body["level"] == "none"
    assert body["components"] == []


def test_health_with_holdings(client):
    register_user(client)
    add_holding(client, "AAPL", 10, 150)

    body = client.get("/api/insights/health").json()
    assert 0 < body["score"] <= 100
    assert body["grade"] in {"A", "B", "C", "D", "F"}
    assert body["priced_count"] == 1
    keys = [component["key"] for component in body["components"]]
    assert keys == ["diversification", "concentration", "sector", "volatility"]
    assert sum(component["weight"] for component in body["components"]) == 1.0
    assert body["tips"]
    assert body["summary"]

    concentration = next(
        component
        for component in body["components"]
        if component["key"] == "concentration"
    )
    assert concentration["score"] == 0


def test_data_quality_report(client):
    register_user(client)
    body = client.get("/api/insights/data-quality").json()

    assert body["total_symbols"] == 4
    assert body["trading_days"] == 5
    assert body["latest_date"] == "2017-12-29"
    assert body["complete_symbols"] == 3
    assert body["incomplete_symbols"] == 1

    jpm = next(item for item in body["symbols"] if item["symbol"] == "JPM")
    assert jpm["rows"] == 0
    assert jpm["missing_days"] == 5
    assert jpm["complete"] is False


def test_what_if_simulation(client):
    register_user(client)
    response = client.post(
        "/api/simulator/what-if",
        json={"allocations": {"AAPL": 1000, "MSFT": 1000}},
    )
    assert response.status_code == 200
    body = response.json()

    assert body["invested_total"] == 2000.0
    assert body["hhi"] == 0.5
    assert body["effective_positions"] == 2.0
    assert body["portfolio_volatility"] is not None
    assert body["expected_annual_return_percent"] != 0
    assert [item["weight_percent"] for item in body["holdings"]] == [50.0, 50.0]
    assert body["current"]["value"] == 0
    assert body["changes"]["volatility"] is None
    assert any("50% of the simulated portfolio" in warning for warning in body["warnings"])
    assert any("Simulated volatility" in warning for warning in body["warnings"])


def test_what_if_validation(client):
    register_user(client)
    unknown = client.post(
        "/api/simulator/what-if",
        json={"allocations": {"ZZZZ": 100}},
    )
    assert unknown.status_code == 422

    negative = client.post(
        "/api/simulator/what-if",
        json={"allocations": {"AAPL": 0}},
    )
    assert negative.status_code == 422

    missing = client.post(
        "/api/simulator/what-if",
        json={"allocations": {"JPM": 100}},
    )
    assert missing.status_code == 422


def test_risk_profile_questionnaire(client):
    register_user(client)

    questions = client.get("/api/risk-profile/questions").json()
    assert questions["count"] == 4
    assert questions["max_score"] == 8
    assert len(questions["questions"]) == 4

    aggressive = client.post(
        "/api/risk-profile/quiz",
        json={"answers": {"horizon": 2, "drawdown": 2, "experience": 2, "goal": 2}},
    )
    assert aggressive.status_code == 200
    body = aggressive.json()
    assert body["score"] == 8
    assert body["risk_profile"] == "aggressive"
    assert body["user"]["risk_profile"] == "aggressive"

    recommendations = client.get("/api/recommendations").json()
    assert recommendations["profile"] == "aggressive"
    assert recommendations["volatility_cap"] is None

    conservative = client.post(
        "/api/risk-profile/quiz",
        json={"answers": {"horizon": 0, "drawdown": 0, "experience": 0, "goal": 0}},
    ).json()
    assert conservative["risk_profile"] == "conservative"
    assert client.get("/api/me").json()["risk_profile"] == "conservative"

    recommended = client.get("/api/recommendations").json()
    assert recommended["profile"] == "conservative"
    assert recommended["volatility_cap"] == 25.0

    incomplete = client.post(
        "/api/risk-profile/quiz",
        json={"answers": {"horizon": 1}},
    )
    assert incomplete.status_code == 422

    out_of_range = client.post(
        "/api/risk-profile/quiz",
        json={"answers": {"horizon": 9, "drawdown": 1, "experience": 1, "goal": 1}},
    )
    assert out_of_range.status_code == 422
```

---

## `tests\test_learning.py`

```python
from uuid import uuid4

from backend.services.learning_service import TOPIC_BY_ID


def register_user(client):
    email = f"learning-{uuid4().hex[:10]}@example.com"
    response = client.post(
        "/api/register",
        json={
            "name": "Learning Investor",
            "email": email,
            "password": "StrongPass123",
            "family_income": 900000,
            "account_balance": 30000,
            "used_platform": False,
        },
    )
    assert response.status_code == 201
    return email


def correct_answers(topic_id):
    return {
        question["id"]: question["answer"]
        for question in TOPIC_BY_ID[topic_id]["questions"]
    }


def wrong_answers(topic_id):
    return {
        question["id"]: (question["answer"] + 1) % len(question["options"])
        for question in TOPIC_BY_ID[topic_id]["questions"]
    }


def submit(client, topic_id, answers):
    return client.post(
        f"/api/learning/topics/{topic_id}/quiz", json={"answers": answers}
    )


def test_learning_requires_auth(client):
    client.cookies.clear()
    assert client.get("/api/learning/topics").status_code == 401
    assert client.get("/api/learning/progress").status_code == 401
    response = submit(client, "stock-basics", {"q1": 0, "q2": 0, "q3": 0})
    assert response.status_code == 401


def test_topic_catalog(client):
    register_user(client)
    body = client.get("/api/learning/topics").json()

    assert body["count"] == 4
    assert {topic["id"] for topic in body["topics"]} == set(TOPIC_BY_ID)
    for topic in body["topics"]:
        assert topic["question_count"] == 3
        assert topic["best_score"] is None
        assert topic["completed_at"] is None
        assert topic["passed"] is False


def test_topic_detail_hides_answers(client):
    register_user(client)
    for topic_id in TOPIC_BY_ID:
        response = client.get(f"/api/learning/topics/{topic_id}")
        assert response.status_code == 200

        body = response.json()
        assert len(body["lesson"]) == 3
        assert len(body["questions"]) == 3
        for question in body["questions"]:
            assert set(question) == {"id", "prompt", "options"}
            assert len(question["options"]) >= 3

        text = response.text
        assert "correct_option" not in text
        assert "explanation" not in text


def test_perfect_quiz_and_progress(client):
    register_user(client)
    response = submit(client, "stock-basics", correct_answers("stock-basics"))
    assert response.status_code == 200

    body = response.json()
    assert body["score"] == 100.0
    assert body["correct_count"] == 3
    assert body["total"] == 3
    assert body["passed"] is True
    assert body["best_score"] == 100.0
    assert body["completed_at"]
    assert len(body["feedback"]) == 3
    assert all(item["correct"] for item in body["feedback"])

    topic = client.get("/api/learning/topics/stock-basics").json()
    assert topic["passed"] is True
    assert topic["best_score"] == 100.0

    progress = client.get("/api/learning/progress").json()
    assert progress["total_topics"] == 4
    assert progress["completed_topics"] == 1
    assert progress["average_best_score"] == 100.0


def test_failed_quiz_then_best_score_retained(client):
    register_user(client)

    failed = submit(client, "risk-return", wrong_answers("risk-return")).json()
    assert failed["score"] == 0.0
    assert failed["passed"] is False
    assert failed["completed_at"] is None
    assert failed["best_score"] == 0.0

    progress = client.get("/api/learning/progress").json()
    assert progress["completed_topics"] == 0

    passed = submit(client, "risk-return", correct_answers("risk-return")).json()
    assert passed["score"] == 100.0
    assert passed["best_score"] == 100.0
    completed_at = passed["completed_at"]
    assert completed_at

    again = submit(client, "risk-return", wrong_answers("risk-return")).json()
    assert again["score"] == 0.0
    assert again["best_score"] == 100.0
    assert again["completed_at"] == completed_at


def test_partial_score_and_average(client):
    register_user(client)
    answers = correct_answers("diversification")
    first_question = TOPIC_BY_ID["diversification"]["questions"][0]
    answers[first_question["id"]] = (
        first_question["answer"] + 1
    ) % len(first_question["options"])

    body = submit(client, "diversification", answers).json()
    assert body["correct_count"] == 2
    assert body["score"] == 66.67
    assert body["passed"] is True

    submit(client, "stock-basics", correct_answers("stock-basics"))
    progress = client.get("/api/learning/progress").json()
    assert progress["completed_topics"] == 2
    assert abs(progress["average_best_score"] - 83.335) < 0.01


def test_quiz_validation(client):
    register_user(client)

    missing = correct_answers("stock-basics")
    missing.pop("q1")
    assert submit(client, "stock-basics", missing).status_code == 422

    extra = correct_answers("stock-basics")
    extra["q9"] = 0
    assert submit(client, "stock-basics", extra).status_code == 422

    out_of_range = correct_answers("stock-basics")
    out_of_range["q1"] = 99
    assert submit(client, "stock-basics", out_of_range).status_code == 422

    assert submit(client, "unknown-topic", {"q1": 0}).status_code == 404
    assert client.get("/api/learning/topics/unknown-topic").status_code == 404
```

---

## `tests\test_nlp.py`

```python
from backend.nlp import (
    extract_entities,
    extract_intent,
    extract_keywords,
    news_for,
    sentiment,
    subword_tokenize,
    term_frequencies,
    tfidf,
    tokenize,
)


def test_tokenize_lowercases_and_removes_punctuation_and_stopwords():
    tokens = tokenize("Boeing BEATS estimates, on strong 787 sales!")
    assert "boeing" in tokens
    assert "beats" in tokens
    assert "strong" in tokens
    assert "787" in tokens
    assert "on" not in tokens
    assert "," not in " ".join(tokens)


def test_tokenize_can_keep_stopwords():
    tokens = tokenize("The stock is up", remove_stopwords=False)
    assert tokens == ["the", "stock", "is", "up"]


def test_subword_tokenization():
    subwords = subword_tokenize("volatility", remove_stopwords=False)
    assert "volatility" in subwords
    assert any(piece.startswith("<") for piece in subwords)
    assert len(subwords) > 1


def test_term_frequencies_and_keywords():
    text = "strong sales strong growth sales sales"
    freqs = term_frequencies(text)
    assert freqs["sales"] == 3
    assert freqs["strong"] == 2
    keywords = extract_keywords([text], top_k=2)
    assert keywords[0]["keyword"] == "sales"
    assert keywords[0]["count"] == 3


def test_tfidf_weighting():
    docs = ["strong growth and profit", "strong growth", "market noise noise noise"]
    scored = tfidf(docs, top_k=5)
    assert scored
    assert all("keyword" in row and "score" in row for row in scored)


def test_financial_sentiment_lexicon():
    assert sentiment("Boeing beats estimates, strong growth and record profit")["label"] == "bullish"
    assert sentiment("Missed estimates, weak sales, guidance cut, lawsuit and losses")["label"] == "bearish"
    assert sentiment("The stock traded in a normal session")["label"] == "neutral"


def test_mock_news_for_required_tickers():
    for symbol in ("BA", "MCD", "CAT", "HD", "AABA"):
        payload = news_for(symbol)
        assert payload["symbol"] == symbol
        assert len(payload["headlines"]) >= 3
        assert payload["keywords"]
        assert payload["sentiment"]["label"] in ("bullish", "neutral", "bearish")
        assert payload["is_mock"] is True


def test_entity_and_intent_extraction():
    known = ["AABA", "BA", "MCD", "CAT", "HD", "AAPL"]
    sectors = ["Technology", "Industrials", "Consumer Discretionary"]
    question = "Which conservative stock has the lowest volatility?"
    entities = extract_entities(question, known, sectors)
    assert entities["profile"] == "conservative"
    assert "volatility" in entities["metrics"]
    intent = extract_intent(question, entities)
    assert intent["metric"] == "volatility"
    assert intent["direction"] == "lowest"

    penalty_q = "Why does AABA have a penalty?"
    p_entities = extract_entities(penalty_q, known, sectors)
    assert p_entities["tickers"] == ["AABA"]
    p_intent = extract_intent(penalty_q, p_entities)
    assert p_intent["kind"] in ("explain", "penalty")


def test_nlp_query_endpoint_lowest_volatility(client):
    response = client.post(
        "/api/nlp/query",
        json={"question": "Which conservative stock has the lowest volatility?"},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["answer"]
    assert body["intent"]["metric"] == "volatility"
    assert body["profile_used"] == "conservative"
    assert body["entities"]["profile"] == "conservative"
    assert body["volatility_cap"] == 25.0
    if body["data"]:
        assert body["data"]["volatility_percent"] <= 25.0


def test_nlp_query_endpoint_penalty(client):
    response = client.post(
        "/api/nlp/query",
        json={"question": "Why does AAPL have a penalty?"},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["answer"]
    assert body["entities"]["tickers"] == ["AAPL"]
    assert body["data"]["symbol"] == "AAPL"


def test_nlp_news_endpoint(client):
    response = client.get("/api/nlp/news/AABA")
    assert response.status_code == 200
    body = response.json()
    assert body["symbol"] == "AABA"
    assert body["keywords"]
    assert body["sentiment"]["label"] in ("bullish", "neutral", "bearish")


def test_nlp_tokenize_endpoint(client):
    response = client.post("/api/nlp/tokenize", json={"text": "Strong growth, strong sales!"})
    assert response.status_code == 200
    body = response.json()
    assert body["tokens"] == ["strong", "growth", "strong", "sales"]
    assert body["sentiment"]["label"] == "bullish"
```

---

## `tests\test_novelty.py`

```python
from backend.services.novelty_service import novelty_scores


def test_novelty_scores_flags_unusual_value():
    returns = [(str(i), 0.0) for i in range(10)] + [("x", 0.5)]
    scores = novelty_scores(returns, threshold=2.0)
    by_label = {item["label"]: item for item in scores}
    assert by_label["x"]["novelty_score"] > by_label["0"]["novelty_score"]
    assert by_label["x"]["is_novel"] is True
    assert by_label["0"]["is_novel"] is False
    assert by_label["x"]["direction"] == "up"


def test_novelty_scores_constant_series_has_no_novelty():
    returns = [(str(i), 0.01) for i in range(5)]
    scores = novelty_scores(returns, threshold=3.0)
    assert all(item["novelty_score"] == 0.0 for item in scores)
    assert not any(item["is_novel"] for item in scores)


def test_novelty_scores_needs_at_least_three_points():
    assert novelty_scores([("a", 0.0), ("b", 1.0)]) == []
    assert novelty_scores([]) == []


def test_novelty_scores_marks_down_direction():
    returns = [(str(i), 0.0) for i in range(10)] + [("x", -0.5)]
    scores = novelty_scores(returns, threshold=2.0)
    by_label = {item["label"]: item for item in scores}
    assert by_label["x"]["direction"] == "down"
    assert by_label["x"]["is_novel"] is True


def test_novelty_endpoint(client):
    response = client.get("/api/stocks/AAPL/novelty")
    assert response.status_code == 200
    body = response.json()
    assert body["symbol"] == "AAPL"
    assert body["observations"] == 4
    assert body["threshold"] == 3.0
    assert isinstance(body["novel_days"], list)
    assert body["novel_count"] >= len(body["novel_days"])


def test_novelty_endpoint_unknown_symbol(client):
    response = client.get("/api/stocks/ZZZZ/novelty")
    assert response.status_code == 404
```

---

## `tests\test_portfolio.py`

```python
from uuid import uuid4


def register_user(client):
    email = f"portfolio-{uuid4().hex[:10]}@example.com"
    response = client.post(
        "/api/register",
        json={
            "name": "Portfolio Investor",
            "email": email,
            "password": "StrongPass123",
            "family_income": 1000000,
            "account_balance": 50000,
            "used_platform": True,
        },
    )
    assert response.status_code == 201
    return email


def add_holding(client, symbol, quantity, price, purchase_date="2017-06-01"):
    return client.post(
        "/api/holdings",
        json={
            "symbol": symbol,
            "quantity": quantity,
            "purchase_price": price,
            "purchase_date": purchase_date,
        },
    )


def test_portfolio_requires_auth(client):
    client.cookies.clear()
    assert client.get("/api/portfolio").status_code == 401


def test_empty_portfolio(client):
    register_user(client)
    response = client.get("/api/portfolio")
    assert response.status_code == 200
    body = response.json()
    assert body["count"] == 0
    assert body["as_of"] is None
    assert body["total_value"] == 0
    assert body["total_cost"] == 0
    assert body["total_pl"] == 0
    assert body["total_pl_percent"] == 0
    assert body["holdings"] == []


def test_add_holding_valuation(client):
    register_user(client)
    response = add_holding(client, "aapl", 10, 150)
    assert response.status_code == 201

    body = response.json()
    item = body["holdings"][0]
    assert item["symbol"] == "AAPL"
    assert item["latest_close"] == 170.0
    assert item["as_of"] == "2017-12-29"
    assert item["market_value"] == 1700.0
    assert item["cost_basis"] == 1500.0
    assert item["unrealized_pl"] == 200.0
    assert item["return_percent"] == 13.33
    assert item["allocation_percent"] == 100.0
    assert body["total_value"] == 1700.0
    assert body["total_pl"] == 200.0
    assert body["total_pl_percent"] == 13.33
    assert body["as_of"] == "2017-12-29"


def test_weighted_average_merge(client):
    register_user(client)
    add_holding(client, "AAPL", 10, 150, "2017-06-01")
    body = add_holding(client, "AAPL", 10, 160, "2017-08-01").json()

    item = body["holdings"][0]
    assert body["count"] == 1
    assert item["quantity"] == 20
    assert item["purchase_price"] == 155.0
    assert item["cost_basis"] == 3100.0
    assert item["market_value"] == 3400.0
    assert item["unrealized_pl"] == 300.0
    assert item["return_percent"] == 9.68
    assert item["purchase_date"] == "2017-06-01"


def test_allocation_across_holdings(client):
    register_user(client)
    add_holding(client, "AAPL", 10, 150)
    body = add_holding(client, "MSFT", 10, 50).json()

    assert body["count"] == 2
    assert body["total_value"] == 2450.0
    assert body["total_cost"] == 2000.0
    assert body["total_pl"] == 450.0
    assert body["total_pl_percent"] == 22.5

    allocations = {item["symbol"]: item["allocation_percent"] for item in body["holdings"]}
    assert allocations == {"AAPL": 69.39, "MSFT": 30.61}


def test_unpriced_holding_is_flagged(client):
    register_user(client)
    add_holding(client, "AAPL", 10, 150)
    body = add_holding(client, "JPM", 5, 100).json()

    assert body["count"] == 2
    assert body["priced_count"] == 1
    assert body["unpriced_count"] == 1

    flagged = next(item for item in body["holdings"] if item["symbol"] == "JPM")
    assert flagged["priced"] is False
    assert flagged["market_value"] is None
    assert flagged["unrealized_pl"] is None
    assert flagged["allocation_percent"] == 0.0
    assert body["total_value"] == 1700.0
    assert body["total_cost"] == 1500.0


def test_unknown_symbol_rejected(client):
    register_user(client)
    response = add_holding(client, "ZZZZ", 1, 100)
    assert response.status_code == 404


def test_invalid_quantity_and_price_rejected(client):
    register_user(client)
    assert add_holding(client, "AAPL", 0, 150).status_code == 422
    assert add_holding(client, "AAPL", 10, 0).status_code == 422


def test_future_purchase_date_rejected(client):
    register_user(client)
    response = add_holding(client, "AAPL", 1, 150, "2999-01-01")
    assert response.status_code == 422


def test_delete_holding(client):
    register_user(client)
    add_holding(client, "AAPL", 10, 150)

    response = client.delete("/api/holdings/aapl")
    assert response.status_code == 200
    assert response.json()["count"] == 0

    assert client.delete("/api/holdings/AAPL").status_code == 404
```

---

## `tests\test_random_forest.py`

```python
import numpy as np

from backend.algorithms.random_forest import RandomForestRegressor
from backend.services.random_forest_service import (
    build_training_set,
    predict_next_return,
    predict_next_return_for_symbol,
)


def test_learns_simple_linear_relationship():
    rng = np.random.default_rng(42)
    X = rng.uniform(0, 1, size=(200, 2))
    y = 3.0 * X[:, 0] - 2.0 * X[:, 1]
    model = RandomForestRegressor(n_estimators=50, random_state=0).fit(X, y)
    preds = model.predict(X)
    rmse = float(np.sqrt(np.mean((preds - y) ** 2)))
    assert rmse < 0.1


def test_deterministic_with_random_state():
    rng = np.random.default_rng(1)
    X = rng.normal(size=(50, 3))
    y = rng.normal(size=50)
    a = RandomForestRegressor(n_estimators=10, random_state=7).fit(X, y).predict(X)
    b = RandomForestRegressor(n_estimators=10, random_state=7).fit(X, y).predict(X)
    np.testing.assert_allclose(a, b)


def test_predict_accepts_single_row():
    X = np.array([[0.0], [1.0], [2.0], [3.0]])
    y = np.array([0.0, 1.0, 2.0, 3.0])
    model = RandomForestRegressor(n_estimators=5, random_state=0).fit(X, y)
    out = model.predict([[2.5]])
    assert out.shape == (1,)
    assert np.isfinite(out[0])


def test_invalid_inputs_raise():
    model = RandomForestRegressor(n_estimators=2)
    try:
        model.fit(np.array([]), np.array([]))
    except ValueError:
        pass
    else:
        raise AssertionError("empty fit should raise")
    try:
        RandomForestRegressor(n_estimators=2, random_state=0).predict([[1.0]])
    except ValueError:
        pass
    else:
        raise AssertionError("predict before fit should raise")


def test_build_training_set():
    returns = np.arange(10, dtype=float)
    X, y = build_training_set(returns, window=3)
    assert X.shape == (7, 3)
    np.testing.assert_allclose(X[0], [0.0, 1.0, 2.0])
    np.testing.assert_allclose(y[0], 3.0)
    np.testing.assert_allclose(y[-1], 9.0)


def test_predict_next_return_on_synthetic_prices():
    closes = [100.0 * (1.01 ** i) for i in range(60)]
    prediction = predict_next_return(closes, window=5, n_estimators=20)
    assert prediction is not None
    assert abs(prediction - 0.01) < 0.005


def test_predict_next_return_returns_none_when_not_enough_data():
    assert predict_next_return([100.0, 101.0, 102.0], window=5) is None


def test_predict_next_return_for_symbol_short_history(client):
    from backend import database

    with database.get_conn() as connection:
        prediction = predict_next_return_for_symbol(connection, "AAPL", n_estimators=5)
    assert prediction is None
```

---

## `tests\test_recommendations.py`

```python
from uuid import uuid4

from backend import database


def register_user(client):
    email = f"rec-{uuid4().hex[:10]}@example.com"
    response = client.post(
        "/api/register",
        json={
            "name": "Recommendation Investor",
            "email": email,
            "password": "StrongPass123",
            "family_income": 1200000,
            "account_balance": 60000,
            "used_platform": True,
        },
    )
    assert response.status_code == 201
    return email


def user_id_for(email):
    with database.get_conn() as connection:
        return connection.execute(
            "SELECT id FROM users WHERE email = ?", (email,)
        ).fetchone()["id"]


def set_experience(email, level):
    with database.get_conn() as connection:
        connection.execute(
            "UPDATE users SET experience_level = ? WHERE email = ?", (level, email)
        )


def add_holding(client, symbol, quantity, price, purchase_date="2017-12-01"):
    response = client.post(
        "/api/holdings",
        json={
            "symbol": symbol,
            "quantity": quantity,
            "purchase_price": price,
            "purchase_date": purchase_date,
        },
    )
    assert response.status_code == 201


def test_recommendations_require_auth(client):
    client.cookies.clear()
    assert client.get("/api/recommendations").status_code == 401


def test_default_moderate_profile(client):
    register_user(client)
    body = client.get("/api/recommendations").json()

    assert body["profile"] == "moderate"
    assert body["volatility_cap"] == 40.0
    assert body["count"] == 3
    assert body["candidates_considered"] == 3
    assert body["generated_at"]

    scores = [item["score"] for item in body["recommendations"]]
    assert scores == sorted(scores, reverse=True)
    assert len({item["symbol"] for item in body["recommendations"]}) == 3

    for item in body["recommendations"]:
        assert 0 < item["volatility_percent"] <= 40
        assert item["rationale"]
        assert "not a forecast" in item["rationale"]


def test_limit_parameter(client):
    register_user(client)
    body = client.get("/api/recommendations", params={"limit": 2}).json()
    assert body["count"] == 2
    assert body["limit"] == 2


def test_conservative_profile_filters_volatility(client):
    email = register_user(client)
    set_experience(email, "beginner")

    body = client.get("/api/recommendations").json()
    assert body["profile"] == "conservative"
    assert body["volatility_cap"] == 25.0
    assert body["count"] >= 1
    for item in body["recommendations"]:
        assert item["volatility_percent"] <= 25.0

    with database.get_conn() as connection:
        stored = connection.execute(
            "SELECT COUNT(*) AS total FROM recommendations WHERE user_id = ?",
            (user_id_for(email),),
        ).fetchone()["total"]
    assert stored == body["count"]


def test_aggressive_profile_has_no_cap(client):
    email = register_user(client)
    set_experience(email, "advanced")

    body = client.get("/api/recommendations").json()
    assert body["profile"] == "aggressive"
    assert body["volatility_cap"] is None
    assert body["count"] == 3


def test_sector_penalty_and_already_held(client):
    register_user(client)
    add_holding(client, "AAPL", 10, 150)

    body = client.get("/api/recommendations", params={"limit": 10}).json()
    assert body["count"] == 3

    for item in body["recommendations"]:
        expected = item["risk_adjusted_ratio"]
        if item["sector_weight_percent"] >= 50:
            expected *= 0.75
        assert abs(item["score"] - expected) < 0.01
        assert item["already_held"] == (item["symbol"] == "AAPL")
        if item["sector"] == "Technology":
            assert item["sector_weight_percent"] == 100.0
            assert "score was reduced" in item["rationale"]

    held = [item for item in body["recommendations"] if item["already_held"]]
    assert len(held) == 1


def test_recommendations_persist_without_duplicates(client):
    email = register_user(client)
    first = client.get("/api/recommendations").json()
    second = client.get("/api/recommendations").json()

    with database.get_conn() as connection:
        stored = connection.execute(
            "SELECT COUNT(*) AS total FROM recommendations WHERE user_id = ?",
            (user_id_for(email),),
        ).fetchone()["total"]

    assert first["count"] == second["count"] == stored
    assert first["recommendations"][0]["symbol"] == second["recommendations"][0]["symbol"]
```

---

## `tests\test_risk.py`

```python
from uuid import uuid4


def register_user(client):
    email = f"risk-{uuid4().hex[:10]}@example.com"
    response = client.post(
        "/api/register",
        json={
            "name": "Risk Investor",
            "email": email,
            "password": "StrongPass123",
            "family_income": 800000,
            "account_balance": 40000,
            "used_platform": True,
        },
    )
    assert response.status_code == 201
    return email


def add_holding(client, symbol, quantity, price, purchase_date="2017-12-01"):
    response = client.post(
        "/api/holdings",
        json={
            "symbol": symbol,
            "quantity": quantity,
            "purchase_price": price,
            "purchase_date": purchase_date,
        },
    )
    assert response.status_code == 201


def test_risk_requires_auth(client):
    client.cookies.clear()
    assert client.get("/api/risk").status_code == 401


def test_empty_portfolio_risk(client):
    register_user(client)
    body = client.get("/api/risk").json()
    assert body["risk_level"] == "none"
    assert body["portfolio_volatility"] is None
    assert body["alerts"] == []
    assert body["holdings"] == []


def test_single_holding_risk(client):
    register_user(client)
    add_holding(client, "AAPL", 10, 150)

    body = client.get("/api/risk").json()
    assert body["priced_count"] == 1
    assert body["risk_level"] == "high"
    assert body["hhi"] == 1.0
    assert body["effective_positions"] == 1.0
    assert body["max_position_percent"] == 100.0
    assert body["max_position_symbol"] == "AAPL"
    assert body["sector_weights"] == [{"sector": "Technology", "weight_percent": 100.0}]

    stock = body["holdings"][0]
    assert stock["symbol"] == "AAPL"
    assert stock["observations"] == 4
    assert 30 < stock["volatility_percent"] < 35
    assert body["portfolio_volatility"] == stock["volatility_percent"]

    alert_types = {alert["alert_type"] for alert in body["alerts"]}
    assert alert_types == {
        "volatility",
        "concentration",
        "position_size",
        "sector_concentration",
    }


def test_two_holding_portfolio_risk(client):
    register_user(client)
    add_holding(client, "AAPL", 10, 150)
    add_holding(client, "MSFT", 10, 50)

    body = client.get("/api/risk").json()
    assert body["priced_count"] == 2
    assert body["risk_level"] == "high"
    assert body["hhi"] == 0.5752
    assert body["effective_positions"] == 1.74
    assert body["max_position_percent"] == 69.39
    assert body["max_position_symbol"] == "AAPL"
    assert body["sector_weights"] == [{"sector": "Technology", "weight_percent": 100.0}]

    assert 33 < body["portfolio_volatility"] < 35
    for stock in body["holdings"]:
        assert stock["volatility_percent"] is not None
        assert stock["observations"] == 4


def test_unpriced_holding_excluded_from_risk(client):
    register_user(client)
    add_holding(client, "AAPL", 10, 150)
    add_holding(client, "JPM", 5, 100)

    body = client.get("/api/risk").json()
    assert body["priced_count"] == 1
    assert body["unpriced_count"] == 1
    assert body["portfolio_volatility"] is not None
    assert body["sector_weights"] == [{"sector": "Technology", "weight_percent": 100.0}]


def test_alerts_are_persisted_without_duplicates(client):
    register_user(client)
    add_holding(client, "AAPL", 10, 150)

    first = client.get("/api/risk").json()
    stored = client.get("/api/risk/alerts").json()
    assert stored["count"] == len(first["alerts"])
    assert stored["count"] > 0
    assert {alert["severity"] for alert in stored["alerts"]} <= {
        "low",
        "medium",
        "high",
    }

    client.get("/api/risk")
    again = client.get("/api/risk/alerts").json()
    assert again["count"] == stored["count"]
```

---

## `tests\test_stocks.py`

```python
def test_list_stocks(client):
    response = client.get("/api/stocks")
    assert response.status_code == 200
    body = response.json()
    assert body["count"] == 4
    assert body["stocks"][0]["symbol"] == "AAPL"


def test_search_exact_match(client):
    response = client.get("/api/stocks/search", params={"q": "aapl"})
    assert response.status_code == 200
    body = response.json()
    assert body["count"] == 1
    assert body["results"][0]["symbol"] == "AAPL"
    assert body["results"][0]["match"] == "exact"


def test_search_partial_by_company_name(client):
    response = client.get("/api/stocks/search", params={"q": "micro"})
    assert response.status_code == 200
    results = response.json()["results"]
    assert len(results) == 1
    assert results[0]["symbol"] == "MSFT"
    assert results[0]["match"] == "partial"


def test_search_no_match(client):
    response = client.get("/api/stocks/search", params={"q": "zzzz"})
    assert response.status_code == 200
    assert response.json()["count"] == 0


def test_search_requires_query(client):
    response = client.get("/api/stocks/search")
    assert response.status_code == 422


def test_stock_detail(client):
    response = client.get("/api/stocks/AAPL")
    assert response.status_code == 200
    body = response.json()
    assert body["company_name"] == "Apple Inc."
    assert body["latest_price"]["close"] == 170.0
    assert body["history_rows"] == 5


def test_stock_detail_unknown(client):
    response = client.get("/api/stocks/ZZZZ")
    assert response.status_code == 404
```

---

## `tests\test_tokenization.py`

```python
from backend.services.tokenization import tokenize


def test_tokenize_splits_words_and_lowercases():
    assert tokenize("Apple Inc.") == ["apple", "inc"]


def test_tokenize_strips_punctuation():
    assert tokenize("JPMorgan Chase & Co.") == ["jpmorgan", "chase", "co"]
    assert tokenize("Coca-Cola") == ["coca", "cola"]
    assert tokenize("BRK.B") == ["brk", "b"]


def test_tokenize_keeps_digits():
    assert tokenize("3M Company") == ["3m", "company"]
    assert tokenize("Q1 2017 report") == ["q1", "2017", "report"]


def test_tokenize_empty_and_none():
    assert tokenize("") == []
    assert tokenize(None) == []
    assert tokenize("   ") == []
    assert tokenize("... & ...") == []


def test_search_is_case_and_punctuation_insensitive(client):
    response = client.get("/api/stocks/search", params={"q": "apple, inc."})
    assert response.status_code == 200
    results = response.json()["results"]
    assert len(results) == 1
    assert results[0]["symbol"] == "AAPL"


def test_search_matches_tokens_in_any_order(client):
    response = client.get("/api/stocks/search", params={"q": "inc apple"})
    assert response.status_code == 200
    results = response.json()["results"]
    assert len(results) == 1
    assert results[0]["symbol"] == "AAPL"


def test_search_requires_all_tokens_to_match(client):
    response = client.get("/api/stocks/search", params={"q": "apple zzzz"})
    assert response.status_code == 200
    assert response.json()["count"] == 0


def test_search_query_with_only_punctuation(client):
    response = client.get("/api/stocks/search", params={"q": "..."})
    assert response.status_code == 200
    assert response.json()["count"] == 0
```

---

## `tests\test_watchlist_journal.py`

```python
from uuid import uuid4


def register_user(client):
    email = f"watch-{uuid4().hex[:10]}@example.com"
    response = client.post(
        "/api/register",
        json={
            "name": "Watchlist Investor",
            "email": email,
            "password": "StrongPass123",
            "family_income": 900000,
            "account_balance": 40000,
            "used_platform": False,
        },
    )
    assert response.status_code == 201
    return email


def add_holding(client, symbol, quantity, price, note=None):
    payload = {
        "symbol": symbol,
        "quantity": quantity,
        "purchase_price": price,
        "purchase_date": "2017-06-01",
    }
    if note is not None:
        payload["note"] = note
    return client.post("/api/holdings", json=payload)


def test_watchlist_requires_auth(client):
    client.cookies.clear()
    assert client.get("/api/watchlist").status_code == 401


def test_watchlist_flow(client):
    register_user(client)

    added = client.post("/api/watchlist", json={"symbol": "aapl"})
    assert added.status_code == 201
    body = added.json()
    assert body["added"] is True
    assert body["count"] == 1

    item = body["items"][0]
    assert item["symbol"] == "AAPL"
    assert item["company_name"] == "Apple Inc."
    assert item["first_price"] == 170.0
    assert item["latest_close"] == 170.0
    assert item["change"] == 0.0
    assert item["change_percent"] == 0.0
    assert item["priced"] is True

    duplicate = client.post("/api/watchlist", json={"symbol": "AAPL"})
    assert duplicate.status_code == 201
    assert duplicate.json()["added"] is False
    assert duplicate.json()["count"] == 1

    listed = client.get("/api/watchlist").json()
    assert listed["count"] == 1

    removed = client.delete("/api/watchlist/aapl")
    assert removed.status_code == 200
    assert removed.json()["count"] == 0
    assert client.delete("/api/watchlist/AAPL").status_code == 404


def test_watchlist_unknown_symbol(client):
    register_user(client)
    response = client.post("/api/watchlist", json={"symbol": "ZZZZ"})
    assert response.status_code == 404


def test_journal_logs_buys_and_removals(client):
    register_user(client)

    add_holding(client, "AAPL", 10, 150, "Buying the dip")
    add_holding(client, "AAPL", 10, 160)
    add_holding(client, "MSFT", 5, 70)
    client.delete("/api/holdings/MSFT")

    entries = client.get("/api/journal").json()
    assert entries["count"] == 4

    actions = [entry["action"] for entry in entries["entries"]]
    assert actions == ["remove", "buy", "buy", "buy"]

    removed = entries["entries"][0]
    assert removed["symbol"] == "MSFT"
    assert removed["quantity"] == 5
    assert removed["company_name"] == "Microsoft Corporation"

    first_buy = entries["entries"][3]
    assert first_buy["symbol"] == "AAPL"
    assert first_buy["note"] == "Buying the dip"

    second_buy = entries["entries"][2]
    assert second_buy["note"] is None

    limited = client.get("/api/journal", params={"limit": 2}).json()
    assert limited["count"] == 2
```

---

## `train_random_forest.py`

```python
"""Train and save the project's Random Forest stock-return models.

Run from the project folder with:
    .venv\\Scripts\\python.exe train_random_forest.py
"""

import json

from backend import database
from backend.services.model_training_service import train_random_forest


def main() -> None:
    database.init_db()
    with database.get_conn() as connection:
        result = train_random_forest(connection)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
```

---

## `vite.config.js`

```javascript
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  server: {
    host: true,
    open: false,
    port: 5174,
    strictPort: true,
    proxy: {
      "/api": {
        target: "http://127.0.0.1:8010",
        changeOrigin: true,
      },
    },
  },
});
```


