import pytest
from selenium import webdriver
from selenium.common.exceptions import TimeoutException

from data_generators import generate_email, generate_name, generate_password
from pages.account_page import AccountPage
from pages.auth_page import AuthPage
from pages.main_page import MainPage


@pytest.fixture
def driver():
    driver_instance = webdriver.Chrome()

    yield driver_instance
    driver_instance.quit()


@pytest.fixture
def user_credentials():
    return {
        "name": generate_name(),
        "email": generate_email(firstname="arina", lastname="chalysh", cohort="043"),
        "password": generate_password(6),
    }


@pytest.fixture
def auth_page(driver):
    return AuthPage(driver)


@pytest.fixture
def main_page(driver):
    return MainPage(driver)


@pytest.fixture
def account_page(driver):
    return AccountPage(driver)


@pytest.fixture
def registered_user(auth_page):
    for _ in range(5):
        creds = {
            "name": generate_name(),
            "email": generate_email(firstname="arina", lastname="chalysh", cohort="043"),
            "password": generate_password(6),
        }
        auth_page.open_register()
        auth_page.register(creds["name"], creds["email"], creds["password"])
        try:
            auth_page.wait_url_contains("/login", timeout=6)
            return creds
        except TimeoutException:
            continue

    raise AssertionError("Не удалось зарегистрировать нового пользователя после 5 попыток")


@pytest.fixture
def authorized_user(auth_page, registered_user):
    auth_page.open_login()
    auth_page.login(registered_user["email"], registered_user["password"])
    auth_page.wait_url_contains("/")
    return registered_user
