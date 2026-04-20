from selenium.webdriver.common.by import By


class ConstructorLocators:
    # Таб "Булки"
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']/parent::div")
    # Таб "Соусы"
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']/parent::div")
    # Таб "Начинки"
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']/parent::div")

    # Заголовок секции "Булки"
    BUNS_SECTION = (By.XPATH, "//h2[text()='Булки']")
    # Заголовок секции "Соусы"
    SAUCES_SECTION = (By.XPATH, "//h2[text()='Соусы']")
    # Заголовок секции "Начинки"
    FILLINGS_SECTION = (By.XPATH, "//h2[text()='Начинки']")
