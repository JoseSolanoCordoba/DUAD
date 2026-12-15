import random
from faker import Faker

from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from orm_classes import Base, User, Address, Car

DB_URI = 'postgresql://postgres:postgres@localhost:5432/postgres'
engine = create_engine(DB_URI, echo=True)

Base.metadata.create_all(engine)

fake = Faker()

brands_models = {
    "Toyota": ["Corolla", "Yaris", "RAV4"],
    "Honda": ["Civic", "Accord", "CR-V"],
    "Ford": ["Focus", "Mustang", "Escape"],
    "Nissan": ["Sentra", "Versa", "Qashqai"],
    "Hyundai": ["Accent", "Tucson", "Elantra"]
}


def seed_database():

    with Session(engine) as session:

        with session.begin():

            for _ in range(20):

                user = User(
                    name=fake.name(),
                    fullname=fake.name()
                    )                

                # Generate addresses
                for _ in range(random.randint(1, 3)):
                    address = Address(
                        address=fake.street_address()
                    )
                    user.addresses.append(address)

                # Generate cars
                for _ in range(random.randint(0, 3)):
                    brand = random.choice(list(brands_models.keys()))

                    car = Car(
                        brand=brand,
                        model=random.choice(brands_models[brand]),
                        year=random.randint(2015, 2026)
                    )

                    user.cars.append(car)

                session.add(user)

            # Generate cars without an assigned user
            for _ in range(5):

                brand = random.choice(list(brands_models.keys()))

                car = Car(
                    brand=brand,
                    model=random.choice(brands_models[brand]),
                    year=random.randint(2015, 2026)
                )

                session.add(car)

    print("Seed completed successfully!")

if __name__ == "__main__":
    seed_database()