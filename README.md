# Job Portal Automation

## Project Overview

This project automates the Login and Registration functionalities of the Job Portal application using Python and Selenium WebDriver.

Application URL:
https://jobprtal.alarafafragrance.com

---

## Technologies Used

- Python
- Selenium WebDriver
- Faker
- python-dotenv

---

## Project Structure

```text
Automation_Task/
│
├── tests/
│   ├── login.py
│   └── registration.py
│
├── data/
│   └── faker_data.py
│
├── test_cases/
│   └── Test Cases for Login & Registration.xlsx
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

---

## Features Implemented

### Registration Automation

- Generates dynamic user data using Faker
- Fills registration form automatically
- Creates unique users for every execution
- Submits registration form automatically

### Login Automation

- Reads credentials from .env file
- Enters email and password automatically
- Supports Remember Me checkbox
- Submits login form automatically

---

## End-to-End Workflow

1. Registration automation generates a unique user using Faker.
2. User account is registered automatically.
3. Generated credentials can be saved to the `.env` file.
4. Login automation reads credentials from `.env`.
5. Login is performed using the newly registered account.

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Environment Configuration

Create a `.env` file:

```env
BASE_URL=https://jobprtal.alarafafragrance.com

LOGIN_EMAIL=your_email@example.com
LOGIN_PASSWORD=your_password
```

---

## Run Registration Automation

```bash
python tests/registration.py
```

---

## Run Login Automation

```bash
python tests/login.py
```

---

## Test Cases

Manual test cases for Login and Registration are included in:

```text
test_cases/Test Cases for Login & Registration.xlsx
```