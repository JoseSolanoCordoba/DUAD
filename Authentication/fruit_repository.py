from sqlalchemy import insert, select, update

from db import engine, fruit_table


class FruitRepository:
    def __init__(self, engine):
        self.engine = engine

    def create(self, fruitname, price, quantity):
        stmt = (
            insert(fruit_table)
            .values(fruitname=fruitname, price=price, quantity=quantity)
            .returning(fruit_table.c.id)
        )
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()
        return result.first()

    def get_by_fruit_name(self, fruitname):
        stmt = select(fruit_table).where(
            fruit_table.c.fruitname == fruitname,
        )
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            return result.first()

    def get_by_id(self, fruit_id):
        stmt = select(fruit_table).where(fruit_table.c.id == fruit_id)
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            return result.first()

def decrease_quantity(self, fruit_id, quantity):
    stmt = (
        update(fruit_table)
        .where(
            fruit_table.c.id == fruit_id,
            fruit_table.c.quantity >= quantity
        )
        .values(quantity=fruit_table.c.quantity - quantity)
    )

    with self.engine.begin() as conn:
        conn.execute(stmt)

fruit_repository = FruitRepository(engine)