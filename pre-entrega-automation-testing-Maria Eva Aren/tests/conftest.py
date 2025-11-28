import pytest
from utils.helpers import  get_driver


@pytest.fixture(scope="session")  #mantiene el navegador abierto durante toda la sesio
def driver():
    #configuracion para consultar a selenium web driver
    driver = get_driver()
    yield driver
    driver.quit()