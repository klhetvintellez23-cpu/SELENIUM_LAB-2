import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pytest_html import extras


@pytest.fixture
def driver():
    options = Options()

    # En GitHub Actions no hay pantalla física, por eso se usa headless.
    if os.getenv("CI"):
        options.add_argument("--headless=new")

    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1366,768")

    navegador = webdriver.Chrome(options=options)
    navegador.maximize_window()

    yield navegador

    navegador.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        navegador = item.funcargs.get("driver")

        if navegador:
            screenshot = navegador.get_screenshot_as_base64()

            html = f"""
            <div>
                <p><strong>Captura de pantalla del error:</strong></p>
                <img src="data:image/png;base64,{screenshot}"
                     style="width:400px; border:1px solid #ccc;"
                     onclick="window.open(this.src)" />
            </div>
            """

            extra = getattr(report, "extras", [])
            extra.append(extras.html(html))
            report.extras = extra