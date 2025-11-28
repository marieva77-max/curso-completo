#import pytest
#import selenium.webdriver.common.by import By
#import sys
#import os
#sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))  #para importar desde

#from utils.helpers import login_saucedemo, get_driver



#@pytest.fixture(scope="session")  #mantiene el navegador abierto durante toda la sesio
#def driver():
    #configuracion para consultar a selenium web driver
#    driver = get_driver()
#    yield driver
#    driver.quit()


#def test_login(driver): 
#    login_saucedemo(driver)
#    assert "/inventory.html" in driver.current_url
#    titulo = driver.find_element(By.CSS_SELECTOR, 'div.header_secondary_container .title').text
#    assert titulo == "PRODUCTS"
    #logueo de ususario con username y password
    #click al boton de login
    #redirija a la pagina de inventario
    #verificar el titulo de la pagina (ventanita)


#def test_catalogo(driver): 
#    login_saucedemo(driver)
#    productos = driver.find_elements(By.CLASS_NAME, "inventory_list")
#    assert len(productos) > 0

    #logueo de ususario con username y password
    #click al boton de login
    # verificar el titulo del html
    #comprobar si existen productos en la pagina visibles (len()>0)
    #verificar elementos importantes de la pagina

#def test_carrito (driver): 
#    login_saucedemo(driver)
#    productos = driver.find_elements(By.CLASS_NAME, "inventory_list")
#    total_products = len(productos)

#    if total_products >= 2 :    
#        productos[0].find_element(By.TAG_NAME, "button").click()
#        productos[1].find_element(By.TAG_NAME, "button").click()
#        badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
#        assert badge == "2"
    

    #logueo de ususario con username y password
    #click al boton de login 
    # llevarme a la pagina de carrito de compras
    #incremento del carrito al agregar un producto
    #comprobar que el carrito aparezca el producto correctamente
    