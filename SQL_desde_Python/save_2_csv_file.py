import csv
from pathlib import Path
from datetime import date

def extract_and_save_tables(formatted_table, classification):
    try:
        if formatted_table:
            current_directory = Path.cwd()
            file_name = ""
            if classification == "users":
                file_name = "users_data"
            elif classification == "cars":
                file_name = "cars_data"
            elif classification == "rents":
                file_name = "rents_data"
            else:
                raise ValueError("Enter a valid classification table")
            
            file_name = file_name +  "_backup_" + str(date.today()) + ".csv"
            file_path = current_directory / "db_backup" / file_name
            file_path.parent.mkdir(parents=True, exist_ok=True)
        
            with open(file_path, "w", newline="", encoding="utf-8") as file:
                fieldnames = formatted_table[0].keys()
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(formatted_table)
        else:
            raise ValueError("The table is empty")
    except FileNotFoundError:
        print("The specified directory does not exist.")
    except PermissionError:
        print("You don't have permission to write to this file.")
    except IndexError:
        print("The formatted table is empty.")
    except (csv.Error, OSError) as e:
        print(f"Error writing CSV file: {e}")
    except ValueError as ve:
        print(ve)

