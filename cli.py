"""InvestIQ — interactive Python command-line application.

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
        return "—"
    try:
        return f"${float(value):,.2f}"
    except (TypeError, ValueError):
        return "—"


def pct(value, digits: int = 2) -> str:
    if value is None or value == "":
        return "—"
    try:
        return f"{float(value):.{digits}f}%"
    except (TypeError, ValueError):
        return "—"


def signed(value, digits: int = 2) -> str:
    if value is None or value == "":
        return "—"
    try:
        number = float(value)
    except (TypeError, ValueError):
        return "—"
    sign = "+" if number > 0 else ""
    return f"{sign}{number:.{digits}f}"


def qty(value) -> str:
    if value is None:
        return "—"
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
    print(S.dim("─" * min(len(title) + 4, 72)))


def error(message: str) -> None:
    print(S.red(f"  ! {message}"))


def success(message: str) -> None:
    print(S.green(f"  + {message}"))


def note(message: str) -> None:
    print(S.dim(f"  {message}"))


def banner() -> None:
    print()
    print(S.bold("  InvestIQ") + S.dim("  ·  Python portfolio terminal"))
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
            ("1", "Beginner — guided, lower-risk ideas"),
            ("2", "Intermediate — balanced mix"),
            ("3", "Advanced — detailed analytics"),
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
                f"  ·  profile {(self.user['risk_profile'] or 'not set')}"
                f"  ·  value {money(portfolio['total_value'])}"
                f"  ·  risk {risk['risk_level']}"
            )
        )
        print(S.dim("─" * 72))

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
                    money(holding["latest_close"]) if holding["priced"] else "—",
                    money(holding["market_value"]) if holding["priced"] else "—",
                    tone(holding["unrealized_pl"], money(holding["unrealized_pl"]))
                    if holding["priced"]
                    else "—",
                    tone(holding["return_percent"], signed(holding["return_percent"]) + "%")
                    if holding["priced"]
                    else "—",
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

        print(S.dim(f"  {stock['company_name']} · {stock['sector']}"))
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
                bar = "█" * int(round(sector["weight_percent"] / 3))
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
            f" · {result['candidates_considered']} eligible of {len(result['recommendations'])} shown"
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
            f"  {S.bold(explanation['symbol'])} · {explanation['company_name']}"
            f" · score {score_text} · {status} · {rank}"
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
            bar = "█" * int(round(component["score"] / 5))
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
                    else "—",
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
                    cells.append("—".rjust(7) if value is None else f"{value:7.2f}")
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
            marker = S.green("+") if entry["action"] == "buy" else S.red("−")
            action = "Bought" if entry["action"] == "buy" else "Removed"
            line = (
                f"  {marker} {action} {qty(entry['quantity'])} {entry['symbol']}"
                f" @ {money(entry['price'])}"
            )
            print(line)
            print(S.dim(f"      {entry['company_name'] or 'Unknown'} · {entry['created_at']}"))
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
            f" · {result['correct_count']}/{result['total']} correct"
            f" · {verdict} · best {pct(result['best_score'], 0)}"
        )
        for item in result["feedback"]:
            mark = S.green("✓") if item["correct"] else S.red("×")
            print(f"    {mark} {S.dim(item['explanation'])}")
        pause()

    def risk_quiz(self) -> None:
        questionnaire = risk_profile_service.questionnaire()
        heading("Risk profile questionnaire")
        note(f"{questionnaire['count']} questions · max score {questionnaire['max_score']}")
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
            f" · {quality['trading_days']} trading days"
            f" · {quality['first_date']} to {quality['latest_date']}"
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
