import pytest
from page.login_page import LoginPage
#from utils.helpers import URL
#import pytest
from data.data_login import CASOS_LOGIN
from utils.example_csv import get_login_csv, get_login_json
from utils.faker import get_login_faker



@pytest.mark.parametrize("username, password, login_bool", get_login_faker()) #aca uso get login csv o jsnon o el faker según el testeo q haga

def test_login(driver):
    #crear objeto de la clase LoginPage (instanciarlo)
    login_page = LoginPage(driver, username, password, login_bool)
    login_page.open()
    login_page.login(username, password)
   
    if login_bool:
        assert "inventory.html" in driver.current_url
    else:
        assert "inventory.html" not in driver.current_url