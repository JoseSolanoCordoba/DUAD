from db import PgManager
from users_repositories import UserRepository
from cars_repositories import CarRepository

db_manager = PgManager(
    db_name="postgres",
    user="postgres",
    password="postgres",
    host="localhost"
)
#users_repo = UserRepository(db_manager)
cars_repo = CarRepository(db_manager)

