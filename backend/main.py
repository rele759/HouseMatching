import os

import psycopg
from fastapi import FastAPI,HTTPException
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

@app.delete("/api/apartments/{apartment_id}")
def delete_apartment(apartment_id: int):
    with connect_to_database() as connection:
        result = connection.execute(
            "delete from apartments where id = %s", (apartment_id,)
        )
        if result.rowcount == 0:
            raise HTTPException(status_code=404, detail="Apartment not found")
    return {"status": "ok"}
    