# Odoo Lunch Module – Software Testing

This repository contains three different automated test implementations** for the Odoo Lunch module, each demonstrating a different testing approach commonly used in software quality assurance.

The goal of this project is to compare **unit-style Python tests**, **Selenium tests**, and **keyword-driven Robot Framework tests** while validating core Lunch module functionality.

---

### Python Tests
- Written using Odoo’s built-in Python testing framework
- Focuses on backend logic and model behavior
- Fast execution and good for validating business rules

**Used for:**
- Verifying Lunch module logic
- Ensuring expected backend behavior
- Regression testing

---

### Selenium UI Tests (Python)
- Written in **Python using Selenium WebDriver**
- Automates browser interactions with the Odoo web UI
- Simulates real user actions such as:
  - Logging in
  - Navigating to the Lunch module
  - Selecting and ordering lunch items

**Used for:**
- End-to-end UI testing
- Catching UI-related issues
- Validating real user workflows

---

### Keyword-Driven Tests (Robot Framework + Selenium)
- Written using **Robot Framework**
- Uses **SeleniumLibrary**
- Implements a **keyword-driven testing approach**
- Tests are more readable and easier to maintain
- Non-programmers can understand test intent

**Used for:**
- High-level acceptance testing
- Clear separation of logic and test cases
- Readable and reusable test steps

---

## Requirements

- Odoo (tested on Odoo 15)
- Python 3
- Selenium
- Robot Framework
- SeleniumLibrary
- WebDriver (Chrome)

---

## How to Run the Tests

### Activate the Virtual Environment
```bash
cd /opt/odoo15
source odoo-venv/bin/activate
```

### Run Python (Odoo) Tests
```bash
python3 odoo/odoo-bin -c /etc/odoo15.conf -d test_db --test-enable --stop-after-init --test-tags lunch
```
### Run Selenium Tests
```bash
python -m pytest selenium_test/lunch_test_selenium.py -v
```
### Run Keyword-driven Tests
```bash
robot -d results selenium_test/
```


