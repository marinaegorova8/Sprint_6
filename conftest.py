import pytest
from selenium import webdriver
from data import Urls


@pytest.fixture
def driver():
    firefox_driver = webdriver.Firefox()
    firefox_driver.maximize_window()
    firefox_driver.get(Urls.MAIN_PAGE)
    yield firefox_driver
    firefox_driver.quit()