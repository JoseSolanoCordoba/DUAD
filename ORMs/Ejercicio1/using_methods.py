from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from orm_classes import Base, User, Address, Car

DB_URI = 'postgresql://postgres:postgres@localhost:5432/postgres'
engine = create_engine(DB_URI, echo=True)

# Check and create missing tables
Base.metadata.create_all(engine)

with Session(engine) as session:

    # CREATE
    user = User.create(session, "Jose", "Jose Solano")

    car = Car.create(session, "Honda", "CB160F", 2024)

    address = Address.create(session, "San Jose", user)

    # ASSOCIATE CAR WITH USER
    car.associate_user(session, user)

    # UPDATE
    user.update(session, name="Andres")

    car.update(session, year=2025)

    # READ ALL
    users = User.get_all(session)
    cars = Car.get_all(session)
    addresses = Address.get_all(session)

    for user in users:
        print(user)

    # DELETE
    # car.delete(session)