import time
import pytest

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from world_population_page import WorldPopulationPage


@pytest.fixture
def driver():

    driver = webdriver.Chrome()

    yield driver

    driver.quit()


def test_world_population(driver):
    """
    Extract population count continuously
    """

    url = (
        "https://www.theworldcounts.com/challenges/"
        "planet-earth/state-of-the-planet/"
        "world-population-clock-live"
    )

    driver.get(url)

    page = WorldPopulationPage(driver)

    WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located(
            page.POPULATION_COUNT
        )
    )

    print("\nPress CTRL+C to stop...\n")

    try:
        while True:
            print(
                "Population:",
                page.get_population_count()
            )

            time.sleep(1)

    except KeyboardInterrupt:
        print("\nStopped by user.")