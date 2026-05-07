from pages.login_page import LoginPage


def test_login_fallido(driver):
    driver.get("https://www.saucedemo.com/")

    login = LoginPage(driver)
    login.ingresar_credenciales("locked_out_user", "secret_sauce")
    login.click_login()

    mensaje = login.obtener_error()

    assert "locked out" in mensaje


def test_login_exitoso(driver):
    driver.get("https://www.saucedemo.com/")

    login = LoginPage(driver)
    login.ingresar_credenciales("standard_user", "secret_sauce")
    login.click_login()

    assert "inventory.html" in driver.current_url