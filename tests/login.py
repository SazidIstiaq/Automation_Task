from selenium import webdriver
from selenium.webdriver.common.by import By
from dotenv import load_dotenv
import os
import time

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
EMAIL = os.getenv("LOGIN_EMAIL")
PASSWORD = os.getenv("LOGIN_PASSWORD")

driver = webdriver.Chrome()

driver.maximize_window()

driver.get(f"{BASE_URL}/login")

driver.find_element(
    By.NAME,
    "email"
).send_keys(EMAIL)

driver.find_element(
    By.NAME,
    "password"
).send_keys(PASSWORD)

driver.find_element(
    By.ID,
    "remember-me"
).click()

driver.find_element(
    By.XPATH,
    "//button[@type='submit']"
).click()

print("Login Submitted")

time.sleep(5)

driver.quit()