import time
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Variables

SERVER = "http://localhost:8069"
USERNAME = "admin"
PASSWORD = "admin"
PRODUCT_NAME = "Pizza"

@pytest.fixture
def driver():
    options = Options()
    options.binary_location = "/opt/google/chrome/chrome"    
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    service = Service("/usr/bin/chromedriver")  
    driver = webdriver.Chrome(service=service, options=options)
    time.sleep(10)
    yield driver

    driver.quit()

def login(driver):
    driver.get(f"{SERVER}/web/login")

    WebDriverWait(driver, 30).until(
        EC.presence_of_element_located((By.NAME, "login"))
    )

    driver.find_element(By.NAME, "login").send_keys(USERNAME)
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)
    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    WebDriverWait(driver, 30).until(
        EC.presence_of_element_located((By.CLASS_NAME, "o_action_manager"))
    )

def open_lunch_module(driver):
    driver.get(
        f"{SERVER}/web#menu_id=154&action=354&model=lunch.product&view_type=kanban"
    )

    WebDriverWait(driver, 20).until(
        EC.presence_of_element_located(
            (By.XPATH, "//div[contains(@class,'o_kanban_record')]")
        )
    )

def add_product_to_cart(driver, product_name):
    product_xpath = (
        f"//div[contains(@class,'o_kanban_record')]"
        f"//span[text()='{product_name}']"
    )

    WebDriverWait(driver, 60).until(
        EC.element_to_be_clickable((By.XPATH, product_xpath))
    ).click()

    note_field = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//div[contains(@class,'modal-content')]"
                       "//textarea[contains(@class,'o_field_text')]")
        )
    )

    note_field.send_keys(Keys.TAB)

    add_button = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[normalize-space()='Add To Cart']")
        )
    )
    add_button.click()

    time.sleep(2)


def check_product_in_cart(driver, product_name):
    cart_xpath = (
        "//ul[contains(@class,'o_lunch_widget_lines')]"
        f"//li//*[contains(text(),'{product_name}')]"
    )

    WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.XPATH, cart_xpath))
    )


# Test cases
# Test Odoo Login
def test_login_and_open_lunch(driver):
    login(driver)
    open_lunch_module(driver)

# Positive test: Add Lunch to cart
def test_positive_add_lunch_product(driver):
    login(driver)
    open_lunch_module(driver)
    add_product_to_cart(driver, PRODUCT_NAME)
    check_product_in_cart(driver, PRODUCT_NAME)

# Negative Test: Checkout with insufficient money
def test_negative_confirm_without_money(driver):
    login(driver)
    open_lunch_module(driver)
    add_product_to_cart(driver, PRODUCT_NAME)

    order_button = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(@class,'o_lunch_widget_order_button')]")
        )
    )
    order_button.click()

    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located(
            (By.XPATH,
             "//div[contains(@class,'modal-content')]"
             "//h4[contains(text(),'Validation Error')]")
        )
    )
