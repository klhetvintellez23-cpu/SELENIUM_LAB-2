from selenium import webdriver
from pages.login_page import LoginPage


def test_ejecucion_pom():
    driver = webdriver.Chrome()

    try:
        login = LoginPage(driver)

        # Caso de prueba: Login fallido con usuario bloqueado
        print("Ejecutando prueba con Page Object Model...")

        login.abrir_pagina()
        login.ingresar_credenciales("locked_out_user", "secret_sauce")
        login.click_login()

        mensaje = login.obtener_error()

        assert "locked out" in mensaje

        print(f"✅ Prueba completada correctamente: {mensaje}")

    finally:
        driver.quit()


if __name__ == "__main__":
    test_ejecucion_pom()