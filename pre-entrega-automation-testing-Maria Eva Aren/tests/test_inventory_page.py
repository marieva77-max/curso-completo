from test_login_page import LoginPage
from page.inventory_page import InventoryPage
import time



def test_inventory_page (driver):
    login = LoginPage(driver)
    inventory = InventoryPage(driver)


    login.open()
    login.login("standard_user", "secret_sauce")
    

    time. sleep (5)

    inventory.is_at_page()

    inventory.logout()
    time.sleep(5)  #le doy tiempo para saber si estoy en la pagina correcta
    assert "https://www.saucedemo.com" in driver.current_url  #para saber q me sacó y q sigo en la página correcta
    
