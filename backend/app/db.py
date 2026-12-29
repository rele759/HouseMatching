import os
from collections.abc import Iterator

import psycopg
from psycopg.rows import dict_row


def get_db() -> Iterator[psycopg.Connection]:
    """Open a connection to the shared Supabase database for one request."""
    # prepare_threshold=None keeps this compatible with Supabase's connection pooler.
    with psycopg.connect(
        os.environ["DATABASE_URL"],
        row_factory=dict_row,
        connect_timeout=5,
        prepare_threshold=None,
    ) as connection:
        yield connection
