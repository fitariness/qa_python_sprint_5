from locators.auth_locators import AuthLocators


def test_registration_with_valid_data_redirects_to_login(auth_page, user_credentials):
    # Проверяет успешную регистрацию и редирект на страницу входа.
    auth_page.open_register()
    auth_page.register(
        name=user_credentials["name"],
        email=user_credentials["email"],
        password=user_credentials["password"],
    )
    auth_page.wait_url_contains("/login")
    assert auth_page.wait_visible(AuthLocators.LOGIN_TITLE).text == "Вход"


def test_registration_with_short_password_shows_validation_error(auth_page, user_credentials):
    # Проверяет ошибку валидации для короткого пароля при регистрации.
    auth_page.open_register()
    auth_page.register(
        name=user_credentials["name"],
        email=user_credentials["email"],
        password="12345",
    )
    assert auth_page.wait_visible(AuthLocators.INVALID_PASSWORD_ERROR).is_displayed()
