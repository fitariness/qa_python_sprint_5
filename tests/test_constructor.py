from locators.constructor_locators import ConstructorLocators


def _assert_tab_active(tab_element):
    assert "tab_tab_type_current" in tab_element.get_attribute("class")


def test_constructor_tab_buns_can_be_opened(main_page):
    # Проверяет открытие вкладки "Булки" в конструкторе.
    main_page.open_main()
    tab = main_page.open_tab_buns()
    _assert_tab_active(tab)
    assert main_page.wait_visible(ConstructorLocators.BUNS_SECTION).is_displayed()


def test_constructor_tab_sauces_can_be_opened(main_page):
    # Проверяет открытие вкладки "Соусы" в конструкторе.
    main_page.open_main()
    tab = main_page.open_tab_sauces()
    _assert_tab_active(tab)
    assert main_page.wait_visible(ConstructorLocators.SAUCES_SECTION).is_displayed()


def test_constructor_tab_fillings_can_be_opened(main_page):
    # Проверяет открытие вкладки "Начинки" в конструкторе.
    main_page.open_main()
    tab = main_page.open_tab_fillings()
    _assert_tab_active(tab)
    assert main_page.wait_visible(ConstructorLocators.FILLINGS_SECTION).is_displayed()
