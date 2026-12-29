import os

import psycopg
from fastapi import FastAPI
from psycopg.rows import dict_row
from pydantic import BaseModel

app = FastAPI()


def connect_to_database():
    return psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row)


@app.get("/api/apartments")
def get_apartments():
    with connect_to_database() as connection:
        return connection.execute(
            "select id, address, price, rooms from apartments order by id"
        ).fetchall()


class NewApartment(BaseModel):
    address: str
    price: int
    rooms: float


@app.post("/api/apartments")
def add_apartment(apartment: NewApartment):
    with connect_to_database() as connection:
        connection.execute(
            "insert into apartments (address, price, rooms) values (%s, %s, %s)",
            (apartment.address, apartment.price, apartment.rooms),
        )
    return {"status": "ok"}