def check_db_state(users_repo, cars_repo, user_car_repo):
    try:
        users_table = False
        cars_table = False
        user_car_table = False

        #Verifying if tables do exist
        if users_repo.table_exists("users"):
            print("Users table already exists")
            users_table = True
        if cars_repo.table_exists("cars"):
            print("Cars table already exists")
            cars_table = True
        if user_car_repo.table_exists("usercar"):
            print("user_car table already exists")
            user_car_table = True
        if users_table and cars_table and user_car_table:
            #Verifying existence of at least one car
            if len(cars_repo.get_by_state("available")) >= 1:
                print("DB OK. Sistema operativo con normalidad")
                return users_table, cars_table, user_car_table
            else:
                raise Exception("DB ERROR. No hay autos disponibles")
        else:
            return users_table, cars_table, user_car_table
    except Exception as e:
        print(f"Error: {e}")
        exit()