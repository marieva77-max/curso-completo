import pytest
import calculadora


def  test_sumar():
    assert calculadora.sumar(2,4) == 6



def test_dividir_por_cero():
    with pytest.raises(ValueError):
        calculadora.dividir(10,0)

@pytest.mark.parametrize("a,b,esperado",[  
    (2,5,7), #numeros positivos
    (-4,-2,-6), #numeros negativos
    (0,0,0) #numeros ceros
])
def test_sumar_varios(a,b,esperado):
    assert calculadora.suma(a,b) == esperado

@pytest.mark.listo

def test_restar_con_fixture(numeros)
    a,b = numeros 
    assert calculadora.restar(a,b) == 0

def test_sumar_con_fixture(numeros)
    a,b = numeros
    assert calculadora.sumar(a,b) == 10

@pytest.mark.listo
def test_suamr_listo():
    assert calculadora.sumar(1,3) == 4


def test_estructura_dicc():
    dat = {"nombre": "Luisa", "edad": 34}  #evalúa 1 estructura de datos en diccioanrio y lista

    assert "nombre" in data 
    assert "edad" in data

    assert isinstance(data["nombre"], str)  #evalua la clave del diccionario
    assert isinstance(data["edad"], int)  #acá lo mismo

def test_estructura_lista():
    items = [("id":1, "id":2)]

    assert all("id" in item for item in intems)




