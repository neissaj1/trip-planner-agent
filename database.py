import os

import psycopg
from dotenv import load_dotenv
from psycopg.rows import dict_row

load_dotenv()


def connect():
    """Open a connection to the database. Rows come back as dictionaries."""
    return psycopg.connect(
        os.environ["DATABASE_URL"],
        sslmode="require",
        connect_timeout=10,
        row_factory=dict_row,
    )
