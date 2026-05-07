from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    # --- CASO 1: Login Seguro ---
    print("Ejecutando Caso 1: Login seguro...")
    driver.get("https://www.saucedemo.com/")

    user_input = wait.until(
        EC.visibility_of_element_located((By.ID, "user-name"))
    )
    user_input.send_keys("standard_user")

    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    wait.until(EC.url_contains("inventory.html"))
    print("✅ Caso 1 completado: Login exitoso.")

    # --- CASO 2: Agregar al Carrito ---
    print("Ejecutando Caso 2: Agregar producto al carrito...")

    btn_add = wait.until(
        EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))
    )
    btn_add.click()

    badge = wait.until(
        EC.presence_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
    )

    assert badge.text == "1"
    print(f"✅ Caso 2 completado: Carrito tiene {badge.text} producto.")

    # --- CASO 3: Login Fallido ---
    print("Ejecutando Caso 3: Login fallido...")

    driver.get("https://www.saucedemo.com/")

    wait.until(
        EC.visibility_of_element_located((By.ID, "user-name"))
    ).send_keys("locked_out_user")

    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    error_container = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "h3[data-test='error']"))
    )

    assert "locked out" in error_container.text
    print(f"✅ Caso 3 completado: {error_container.text}")

finally:
    driver.quit()