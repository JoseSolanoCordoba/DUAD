from db import PgManager
from users_repositories import UserRepository
from cars_repositories import CarRepository
from user_car_repositories import UserCarRepository

try:
    #Trying to connect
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
    #Verifying if tables already exist
    if not users_repo.create_and_insert_users_table():
        print("Users Table already exists")
    if not cars_repo.create_and_insert_cars_table():
        print("Cars Table already exists")
    if not user_car_repo.create_and_insert_user_car_table():
        print("Rents Table already exists")

    #Verifying existence of at least one car
    if len(cars_repo.get_all()) >= 1:
        print("DB OK. Sistema operativo con normalidad")
    else:
        raise Exception("DB ERROR. No hay autos disponibles")

except Exception as e:
    print(f"Error: {e}")