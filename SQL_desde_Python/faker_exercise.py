import random
from faker import Faker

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
