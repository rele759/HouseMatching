import os

import psycopg
from fastapi import FastAPI
from psycopg.rows import dict_row

app = FastAPI()


def connect_to_database():
    return psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row)
