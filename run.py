"""InvestIQ — Python API entry point.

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
