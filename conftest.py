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


def _create_single_user():
    return {
        "name": generate_name(),
        "email": generate_email(firstname="arina", lastname="chalysh", cohort="043"),
        "password": generate_password(6),
    }


@pytest.fixture(scope="session")
def registered_user():
    temp_driver = webdriver.Chrome()
    temp_auth_page = AuthPage(temp_driver)
    creds = _create_single_user()
    temp_auth_page.open_register()
    temp_auth_page.register(creds["name"], creds["email"], creds["password"])
    try:
        temp_auth_page.wait_url_contains("/login", timeout=8)
    except TimeoutException as exc:
        temp_driver.quit()
        raise AssertionError("Не удалось зарегистрировать тестового пользователя") from exc

    temp_driver.quit()
    return creds


@pytest.fixture
def authorized_user(auth_page, registered_user):
    auth_page.open_login()
    auth_page.login(registered_user["email"], registered_user["password"])
    auth_page.wait_url_contains("/")
    return registered_user
