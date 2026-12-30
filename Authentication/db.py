from sqlalchemy import create_engine
from sqlalchemy import MetaData
from sqlalchemy import Table, Column, ForeignKey, Integer, String, Numeric, Date
from datetime import date


DB_URI = "postgresql+psycopg2://postgres:postgres@localhost:5432/postgres"
engine = create_engine(DB_URI)

metadata_obj = MetaData()

user_table = Table(
    "users",
    metadata_obj,
    Column("id", Integer, primary_key=True),
    Column("username", String(30), unique=True, nullable=False),
    Column("password", String, nullable=False),
)

fruit_table = Table(
    "fruit",
    metadata_obj,
    Column("id", Integer, primary_key=True),
    Column("fruitname", String(30), unique=True, nullable=False),
    Column("price", Numeric(10, 2), nullable=False),
    Column("quantity", Integer, nullable=False)
)

invoices_table = Table(
    "invoices",
    metadata_obj,
    Column("id", Integer, primary_key=True),
    Column("user_id", Integer, ForeignKey("users.id"), nullable=False),
    Column("amount", Numeric(10, 2), nullable=False),
    Column("date", Date, default=date.today)
)

metadata_obj.create_all(engine)