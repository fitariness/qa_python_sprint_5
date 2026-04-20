from locators.auth_locators import AuthLocators


def test_open_personal_account_from_header(main_page, account_page, authorized_user):
    # Проверяет переход в личный кабинет по клику в шапке.
    main_page.click_personal_account()
    account_page.assert_account_opened()


def test_return_to_constructor_from_account_via_constructor_link(main_page, account_page, authorized_user):
    # Проверяет возврат из личного кабинета в конструктор по ссылке "Конструктор".
    main_page.click_personal_account()
    account_page.assert_account_opened()
    main_page.click_constructor()
    main_page.wait_url_contains("/")


def test_return_to_constructor_from_account_via_logo(main_page, account_page, authorized_user):
    # Проверяет возврат из личного кабинета в конструктор по логотипу.
    main_page.click_personal_account()
    account_page.assert_account_opened()
    main_page.click_logo()
    main_page.wait_url_contains("/")


def test_logout_from_personal_account(main_page, account_page, authorized_user):
    # Проверяет выход из аккаунта по кнопке "Выход".
    main_page.click_personal_account()
    account_page.assert_account_opened()
    account_page.logout()
    account_page.wait_url_contains("/login")
    assert account_page.wait_visible(AuthLocators.LOGIN_TITLE).is_displayed()
