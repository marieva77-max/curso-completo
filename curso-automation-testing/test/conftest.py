import pytest

@pytest.fixture
def numeros():
    return 5,5

@pytest.fixture   #agrego otra funcion x ejemplo
def decimales ():
    return .3 ,.3
    
#valida sistema login usuario: necesito 1 us y 1 pass
#credenciales = correctas

@pytest.fixture
def usuario_correcto():
    return ("nombre"; "Maria" , "password": "12345")  #con 1 diccionario le paso datos V para poder validar




