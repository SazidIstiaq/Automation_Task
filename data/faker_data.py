from faker import Faker
import random

fake = Faker()

def create_user():

    return {
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "email": fake.email(),
        "phone": f"01{random.randint(100000000,999999999)}",
        "password": "Password@123"
    }