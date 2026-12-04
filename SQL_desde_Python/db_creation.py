from db import PgManager
from users_repositories import UserRepository
from cars_repositories import CarRepository
from user_car_repositories import UserCarRepository
from save_2_csv_file import extract_and_save_tables

db_manager = PgManager(
    db_name="postgres",
    user="postgres",
    password="postgres",
    host="localhost"
)

users_repo = UserRepository(db_manager)
#users_repo.create_and_insert_users_table()
cars_repo = CarRepository(db_manager)
#cars_repo.create_and_insert_cars_table()
user_car_repo = UserCarRepository(db_manager, users_repo, cars_repo)
#user_car_repo.create_and_insert_user_car_table()

extract_and_save_tables(users_repo.get_all(), "users")
extract_and_save_tables(cars_repo.get_all(), "cars")
extract_and_save_tables(user_car_repo.get_all(), "rents")

