
import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_FILE = BASE_DIR / "mini_projects.csv"
DB_FILE = Path(__file__).resolve().parent / "skillmatch.db"


def load_projects():
    df = pd.read_csv(CSV_FILE)

    connection = sqlite3.connect(DB_FILE)
    df.to_sql("projects", connection, if_exists="replace", index=False)
    connection.close()

    print("Database loaded successfully!")
    print("Total projects:", len(df))


def get_all_projects():
    connection = sqlite3.connect(DB_FILE)
    df = pd.read_sql_query("SELECT * FROM projects", connection)
    connection.close()
    return df


if __name__ == "__main__":
    load_projects()
    print(get_all_projects().shape)
