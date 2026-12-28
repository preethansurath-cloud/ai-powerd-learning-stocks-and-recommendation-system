# Highlighted algorithm files and code

This reference contains the source code for the project's Random Forest and NLP implementations, copied from the files listed below.

> The dataset and headlines are historical/demo content. Predictions are estimates and should not be treated as financial advice.

## Random Forest implementation

Source file: `backend/algorithms/random_forest.py`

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

## Random Forest prediction service

Source file: `backend/services/random_forest_service.py`

```python
from __future__ import annotations

import numpy as np

from backend.algorithms.random_forest import RandomForestRegressor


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
        "SELECT close FROM price_history WHERE symbol = ? ORDER BY date",
        (symbol,),
    ).fetchall()
    closes = [float(row["close"]) for row in rows]
    return predict_next_return(
        closes,
        window=window,
        n_estimators=n_estimators,
        max_depth=max_depth,
        random_state=random_state,
    )
```

## NLP tokenizer

Source file: `backend/nlp/tokenizer.py`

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

## NLP sentiment scoring

Source file: `backend/nlp/sentiment.py`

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

## NLP keyword and TF–IDF ranking

Source file: `backend/nlp/keywords.py`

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

## NLP question parsing and intent rules

Source file: `backend/nlp/query.py`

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
                f"{ticker} ({name}) — {target['sector']}. "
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
        f"{winner['sector']} · 2017 return {_fmt_percent(winner['annualized_return_percent'])} · "
        f"volatility {_fmt_percent(winner['volatility_percent'])} · score {winner['score']:.3f}."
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

## Mock headline sentiment and keyword aggregation

Source file: `backend/nlp/news.py`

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

## Stock-search tokenization helper

Source file: `backend/services/tokenization.py`

```python
import re

TOKEN_PATTERN = re.compile(r"[a-z0-9]+")


def tokenize(text: str | None) -> list[str]:
    if not text:
        return []
    return TOKEN_PATTERN.findall(text.lower())
```
