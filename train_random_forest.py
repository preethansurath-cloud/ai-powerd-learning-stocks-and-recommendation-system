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
