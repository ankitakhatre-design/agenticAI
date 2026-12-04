from behave.runner import Context
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def before_scenario(context: Context, scenario) -> None:
    options = Options()
    if __import__("os").getenv("HEADLESS", "false").lower() in {"1", "true", "yes"}:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-notifications")
    context.driver = webdriver.Chrome(options=options)
    context.driver.implicitly_wait(0)


def after_scenario(context: Context, scenario) -> None:
    driver = getattr(context, "driver", None)
    if driver:
        driver.quit()
