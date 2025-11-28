import pytest
import logging
import pathlib



@pytest.fixture
def api_url():
    return "https://jsonplaceholder.typicode.com"  # = URL o ENPOINT


#def pytest_html_summer(prefix):
#    prefix.extend(
#        '<h2>Misión imposible cumplida</h2>',  #subtítulo de html
#        '<div> style="background:gold"></div>'
            

#    )


path_dir = pathlib.Path('logs')
path_dir.mkdir(exist_ok=True)  #corrobora q la carpeta exista xq no sé si existe o no, si no existe q la cree


logging.basicConfig(
    filename= path_dir/ "historial.log", 
    level= logging.INFO,
    format= '%(asctime)s %(levelname)s %(name)s – %(message)s',
    datefmt= '%H:%M:%S'     
)

logger= logging.getLogger()
