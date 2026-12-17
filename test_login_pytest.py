# Run pytest: python -m pytest -v test_login_pytest.py
# Run to see the print out: python -m pytest -v -s test_login_pytest.py

import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.common.by import By


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


def test_valid_login(driver):
    driver.get("https://www.saucedemo.com")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    assert "inventory" in driver.current_url


def test_invalid_login(driver):
    driver.get("https://www.saucedemo.com")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("wrong_password")
    driver.find_element(By.ID, "login-button").click()
    assert "inventory" not in driver.current_url
    assert "do not match" in driver.find_element(
        By.CSS_SELECTOR, "[data-test='error']"
    ).text


def test_locked_out_user(driver):
    driver.get("https://www.saucedemo.com")
    driver.find_element(By.ID, "user-name").send_keys("locked_out_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    assert "inventory" not in driver.current_url
    assert "locked out" in driver.find_element(
        By.CSS_SELECTOR, "[data-test='error']"
    ).text


def test_invalid_username(driver):
    driver.get("https://www.saucedemo.com")
    driver.find_element(By.ID, "user-name").send_keys("wrong_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
    assert "do not match" in error


def test_empty_fields(driver):
    driver.get("https://www.saucedemo.com")
    driver.find_element(By.ID, "login-button").click()
    error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
    assert "Username is required" in error


def test_logout(driver):
    driver.get("https://www.saucedemo.com")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    driver.find_element(By.ID, "react-burger-menu-btn").click()
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))
    ).click()
    WebDriverWait(driver, 10).until(
        EC.url_to_be("https://www.saucedemo.com/")
    )
    assert driver.current_url == "https://www.saucedemo.com/"


def test_add_item_to_cart(driver):
    driver.get("https://www.saucedemo.com")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    add_button = (
        By.CSS_SELECTOR,
        "[data-test='add-to-cart-sauce-labs-backpack']",
    )
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(add_button)
    ).click()

    cart_badge = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
        )
    )
    assert cart_badge.text == "1"


def test_remove_item_from_cart(driver):
    driver.get("https://www.saucedemo.com")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    add_button = (
        By.CSS_SELECTOR,
        "[data-test='add-to-cart-sauce-labs-backpack']",
    )
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(add_button)
    ).click()

    badge = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(badge, "1")
    )

    remove_button = (
        By.CSS_SELECTOR,
        "[data-test='remove-sauce-labs-backpack']",
    )
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(remove_button)
    ).click()

    WebDriverWait(driver, 10).until(EC.invisibility_of_element_located(badge))
    assert driver.find_elements(*badge) == []

##############################################
##############################################
def test_add_four_items_to_cart(driver):
    driver.get("https://www.saucedemo.com")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    items_to_add = [
        ("[data-test='add-to-cart-sauce-labs-backpack']", "Sauce Labs Backpack"),
        ("[data-test='add-to-cart-sauce-labs-bike-light']", "Sauce Labs Bike Light"),
        ("[data-test='add-to-cart-sauce-labs-bolt-t-shirt']", "Sauce Labs Bolt T-Shirt"),
        ("[data-test='add-to-cart-sauce-labs-fleece-jacket']", "Sauce Labs Fleece Jacket"),
    ]

    for selector, _ in items_to_add:
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, selector))
        ).click()

    badge = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(badge, "4")
    )
    assert driver.find_element(*badge).text == "4"

    cart_link = (By.CLASS_NAME, "shopping_cart_link")
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(cart_link)
    ).click()

    item_name_locator = (By.CLASS_NAME, "inventory_item_name")
    WebDriverWait(driver, 10).until(
        lambda current_driver: len(
            current_driver.find_elements(*item_name_locator)
        ) == 4
    )

    cart_item_names = [
        item.text for item in driver.find_elements(*item_name_locator)
    ]
    print(cart_item_names)

    expected_names = [name for _, name in items_to_add]
    assert cart_item_names == expected_names
##################################################
##################################################    
def test_checkout_complete(driver):
    driver.get("https://www.saucedemo.com")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    add_button = (
        By.CSS_SELECTOR,
        "[data-test='add-to-cart-sauce-labs-backpack']",
    )
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(add_button)
    ).click()

    cart_link = (By.CLASS_NAME, "shopping_cart_link")
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(cart_link)
    ).click()

    checkout_button = (By.CSS_SELECTOR, "[data-test='checkout']")
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(checkout_button)
    ).click()

    first_name = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "first-name"))
    )
    first_name.send_keys("Test")   
    last_name = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "last-name"))
    )
    last_name.send_keys("User")
    postal_code = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "postal-code"))
    )
    postal_code.send_keys("12345")
    

    continue_button = (By.CSS_SELECTOR, "[data-test='continue']")
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(continue_button)
    ).click()

    finish_button = (By.CSS_SELECTOR, "[data-test='finish']")
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(finish_button)
    ).click()

    confirmation = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "[data-test='complete-header']")
        )
    )
    assert "Thank you for your order!" in confirmation.text