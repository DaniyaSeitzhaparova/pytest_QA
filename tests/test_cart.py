import pytest
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

logger = logging.getLogger("TestLogger")
logger.setLevel(logging.INFO)

if not logger.hasHandlers():
    ch = logging.StreamHandler()
    ch.setLevel(logging.INFO)
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    ch.setFormatter(formatter)
    logger.addHandler(ch)


@pytest.mark.usefixtures("driver")
def test_add_product_to_cart(driver):
    wait = WebDriverWait(driver, 15)
    logger.info("Starting add to cart test")

    wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@href='/products']"))).click()
    logger.info("Navigated to Products page")

    add_to_cart = wait.until(
        EC.element_to_be_clickable((By.XPATH, "(//a[text()='Add to cart'])[1]"))
    )
    driver.execute_script("arguments[0].scrollIntoView(true);", add_to_cart)
    driver.execute_script("arguments[0].click();", add_to_cart)
    logger.info("Clicked 'Add to cart'")

    try:
        wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//a[contains(text(),'View Cart')]")
            )
        ).click()
        logger.info("Clicked 'View Cart' in modal")
    except TimeoutException:
        logger.warning("Modal not found, navigating directly to cart")
        driver.get("https://automationexercise.com/view_cart")

    wait.until(EC.url_contains("view_cart"))
    logger.info("Cart page loaded")

    cart_rows = wait.until(
    EC.presence_of_all_elements_located(
        (By.CSS_SELECTOR, "table.table-condensed tbody tr")
    )
)

    assert len(cart_rows) > 0, "Cart should contain at least one product"
    logger.info(f"Products in cart: {len(cart_rows)}")

    assert len(cart_rows) > 0, "Cart should contain at least one product"
    logger.info(f"Products in cart: {len(cart_rows)}")

    product_name = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "td.cart_description h4 a")
        )
    ).text.strip()

    assert product_name != "", "Product name should be visible"
    logger.info(f"Product in cart: {product_name}")
