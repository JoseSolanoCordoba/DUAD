import random
from faker import Faker
from db import PgManager
from users_repositories import UserRepository
from cars_repositories import CarRepository
from user_car_repositories import UserCarRepository

#Trying to connect
db_manager = PgManager(
    db_name="postgres",
    user="postgres",
    password="postgres",
    host="localhost"
)

users_repo = UserRepository(db_manager)
cars_repo = CarRepository(db_manager)
user_car_repo = UserCarRepository(db_manager, users_repo, cars_repo)

fake = Faker()

def generate_users(quantity=200):
    users = []
    for _ in range(quantity):
        user = {
            "name": fake.unique.name(),
            "email": fake.unique.email(),
            "username": fake.unique.user_name(),
            "password": fake.unique.password(length=16),
            "birth_date": fake.date_of_birth(minimum_age=18, maximum_age=80),
            "account_status": fake.random_element(
                elements=("active", "inactive")
            )
        }
        users.append(user)
    print("Fake users generated successfully")
    return users


def generate_cars(quantity=100):
    brands = [
        "Toyota", "Honda", "Nissan", "Hyundai",
        "Kia", "Ford", "Chevrolet", "BMW",
        "Mercedes-Benz", "Volkswagen", "Mazda",
        "Mitsubishi", "Subaru", "Audi", "Suzuki"
    ]

    cars = []
    for _ in range(quantity):
        car = {
            "brand": random.choice(brands),
            "model": fake.word().capitalize(),
            "manufacturing_year": random.randint(2015, 2026),
            "status": random.choice(["available", "rented", "maintenance"])
        }
        cars.append(car)
    print("Fake cars generated successfully")
    return cars

def generate_rentals(user_ids, car_ids, quantity=None):

    if not user_ids or not car_ids:
        raise ValueError("Users and cars IDs cannot be empty.")
    if quantity is None:
        quantity = random.randint(50, 150)

    rentals = []
    for _ in range(quantity):
        rental = {
            "user_id": random.choice(user_ids),
            "car_id": random.choice(car_ids),
            "rent_date": fake.date_between(
                start_date="-2y",
                end_date="today"
            ),
            "rent_state": random.choice([
                "completed",
                "active",
                "overdue"
            ])
        }

        rentals.append(rental)
    print("Fake rentals generated successfully")
    return rentals


users = generate_users(200)
users_repo.create_table_fake_exercise()
users_repo.insert_users_with_fake(users)

cars = generate_cars(100)
cars_repo.create_table_fake_exercise()
cars_repo.insert_cars_with_fake(cars)

rentals = generate_rentals(users_repo.get_existing_ids(), cars_repo.get_existing_ids())
user_car_repo.create_table_fake_exercise()
user_car_repo.insert_rentals_with_fake(rentals)