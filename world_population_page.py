from selenium.webdriver.common.by import By


class WorldPopulationPage:
    """
    Page Object Model for World Population Page
    """

    # XPath locator
    POPULATION_COUNT = (
        By.XPATH,
        "//div[contains(@class,'counter-ticker')]"
    )

    def __init__(self, driver):
        self.driver = driver

    def get_population_count(self):
        """
        Returns the current population count
        """
        return self.driver.find_element(
            *self.POPULATION_COUNT
        ).text