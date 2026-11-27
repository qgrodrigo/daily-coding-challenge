from datetime import date

def calculate_age(birthday):

    actually_date = date.fromisoformat("2025-11-27")
    birth_date = date.fromisoformat(birthday)

    age = actually_date.year - birth_date.year

    if (actually_date.month, actually_date.day) < (birth_date.month, birth_date.day):
        age -= 1

    print(age)

    return age

## Tests:
calculate_age("2000-11-20") #should return 25.
calculate_age("2000-12-01") #should return 24.
calculate_age("2014-10-25") #should return 11.
calculate_age("1994-01-06") #should return 31.
calculate_age("1994-12-14") #should return 30.