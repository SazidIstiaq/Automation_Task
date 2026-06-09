from selenium import webdriver
from selenium.webdriver.common.by import By
from data.faker_data import create_user
import time

user = create_user()

driver = webdriver.Chrome()

driver.maximize_window()

driver.get(
    "https://jobprtal.alarafafragrance.com/register"
)

print("Generated User:")
print(user)

driver.find_element(
    By.NAME,
    "first_name"
).send_keys(user["first_name"])

driver.find_element(
    By.NAME,
    "last_name"
).send_keys(user["last_name"])

driver.find_element(
    By.NAME,
    "email"
).send_keys(user["email"])

driver.find_element(
    By.NAME,
    "phone"
).send_keys(user["phone"])

driver.find_element(
    By.NAME,
    "password"
).send_keys(user["password"])

driver.find_element(
    By.NAME,
    "confirm_password"
).send_keys(user["password"])

driver.find_element(
    By.XPATH,
    "//button[@type='submit']"
).click()

print("Registration Submitted")

time.sleep(5)

driver.quit()