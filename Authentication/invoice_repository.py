from sqlalchemy import insert, select

from db import engine, invoices_table


class InvoiceRepository:
    def __init__(self, engine):
        self.engine = engine

    def create(self, user_id, amount):
        stmt = (
            insert(invoices_table)
            .values(user_id=user_id, amount=amount)
            .returning(invoices_table.c.id)
        )
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()
        return result.first()

    def get_invoices_by_user_id(self, user_id):
        stmt = select(invoices_table).where(
            invoices_table.c.user_id == user_id,
        )
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            return result.first()

    def get_invoice_by_id(self, invoice_id):
        stmt = select(invoices_table).where(invoices_table.c.id == invoice_id)
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            return result.first()


invoice_repository = InvoiceRepository(engine)