import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import get_logger

logger = get_logger()

VALID_EMAIL = "testu@example.com"
VALID_PASSWORD = "12345"

INVALID_EMAIL = "wrong_email@example.com"
INVALID_PASSWORD = "wrong_password"


def test_valid_login(driver):
    logger.info("Starting valid login test")
    wait = WebDriverWait(driver, 10)

    wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Signup / Login"))).click()
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@data-qa='login-email']"))).send_keys(VALID_EMAIL)
    driver.find_element(By.XPATH, "//input[@data-qa='login-password']").send_keys(VALID_PASSWORD)
    driver.find_element(By.XPATH, "//button[@data-qa='login-button']").click()

    assert "Logged in as" in driver.page_source
    logger.info("Valid login test passed")


def test_invalid_login(driver):
    logger.info("Starting invalid login test")
    wait = WebDriverWait(driver, 10)

    wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Signup / Login"))).click()
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@data-qa='login-email']"))).send_keys(INVALID_EMAIL)
    driver.find_element(By.XPATH, "//input[@data-qa='login-password']").send_keys(INVALID_PASSWORD)
    driver.find_element(By.XPATH, "//button[@data-qa='login-button']").click()

    assert "Your email or password is incorrect!" in driver.page_source
    logger.info("Invalid login test passed")
