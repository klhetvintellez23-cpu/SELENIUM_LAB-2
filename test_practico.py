from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(10)


def ejecutar_pruebas():
    try:
        # --- CASO 1: Login Exitoso ---
        print("Ejecutando Caso 1: Login exitoso...")
        driver.get("https://www.saucedemo.com/")

        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        assert "inventory.html" in driver.current_url
        print("✅ Caso 1 completado con éxito: Login exitoso.")

        # --- CASO 2: Agregar al Carrito ---
        print("Ejecutando Caso 2: Agregar producto al carrito...")

        boton_agregar = driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack")
        boton_agregar.click()

        badge_carrito = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
        assert badge_carrito == "1"

        print("✅ Caso 2 completado con éxito: El carrito muestra 1 producto.")

        # --- CASO 3: Login Fallido con usuario bloqueado ---
        print("Ejecutando Caso 3: Login fallido con usuario bloqueado...")

        driver.get("https://www.saucedemo.com/")

        driver.find_element(By.ID, "user-name").send_keys("locked_out_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        error_msg = driver.find_element(By.CSS_SELECTOR, "h3[data-test='error']").text
        assert "Sorry, this user has been locked out" in error_msg

        print("✅ Caso 3 completado con éxito: Se mostró el error del usuario bloqueado.")

    except Exception as e:
        print(f"❌ Error durante la ejecución: {e}")

    finally:
        driver.quit()


if __name__ == "__main__":
    ejecutar_pruebas()