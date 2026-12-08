from db import PgManager
from users_repositories import UserRepository
from cars_repositories import CarRepository
from user_car_repositories import UserCarRepository
from save_2_csv_file import extract_and_save_tables
from sanity_checks import check_db_state
from faker_exercise import generate_users, generate_cars, generate_rentals

def main():
    print("Welcome to the car rental application!")

    db_manager = PgManager(
        db_name="postgres",
        user="postgres",
        password="postgres",
        host="localhost"
    )
    #Creating repo objects
    users_repo = UserRepository(db_manager)
    cars_repo = CarRepository(db_manager)
    user_car_repo = UserCarRepository(db_manager, users_repo, cars_repo)

    #Checking DB state
    users_table, cars_table, user_car_table = check_db_state(users_repo, cars_repo, user_car_repo)

    if not users_table:
        users_repo.create_users_table()
        users = generate_users(200)
        users_repo.insert_users_with_fake(users)
    if not cars_table:
        cars_repo.create_cars_table()
        cars = generate_cars(100)
        cars_repo.insert_cars_with_fake(cars)
    if not user_car_table:
        user_car_repo.create_user_car_table()
        rentals = generate_rentals(users_repo.get_existing_ids(), cars_repo.get_existing_ids())
        user_car_repo.insert_rentals_with_fake(rentals)

    extract_and_save_tables(users_repo.get_all(), "users")
    extract_and_save_tables(cars_repo.get_all(), "cars")
    extract_and_save_tables(user_car_repo.get_all(), "rents")

if __name__ == "__main__":
    main()