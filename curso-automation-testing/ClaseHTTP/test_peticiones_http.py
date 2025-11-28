import request
import pytest
import pytest_check as check
from faker import Faker
from datetime import datetime
from conftest import logger

fake = Faker()


def validate_api_response(response, expected_status, expected_fields=None, max_time=1.0):
    """Función helper para validar respuestas API con los 5 niveles"""
    # Nivel 1: Status
    assert response.status_code == expected_status
    # Nivel 2: Headers
    if expected_status != 204: # 204 No Content puede no tener
        assert 'application/json' in response.headers.get('Content-Type', '')
    # Nivel 3-4: Estructura y contenido (si hay expected_fields)
    if expected_fields and response.text:
        body = response.json()
        assert expected_fields <= set(body.keys())
    # Nivel 5: Performance
    assert response.elapsed.total_seconds() < max_time
    return response.json() if response.text else {}




class TestGetUser:

    @pytest.mark.get
    def test_get_responde_code(self, api_url):
        response = request.get(api_url + "users")
        #response.headers.get("Content_type")
        #response.elpased.total_seconds
        data = validate_api_response(
           response= response,
           expected_status=200,
           expected_fields=[],
           max_time=2.0       
        )
        
       # assert response.status_code == 200

    @pytest.mark.get
    def test_get_responde_data(self, api_url):
        response = request.get(api_url + "users")  #devuelve un json y éste es la DATA
        #print(response.json())  #Lista
        #print(response.status_code)  #almacena la respuesta del estado de la petición
        data = response.json()  #acá viene 1 lista con varios usuarios
        #print(data[:3])
        


        #data = ["Hola"]
        assert len(data) > 0, f'NO tngo datos en la posición'
        assert isinstance(data, list)  #comparo la data con 1 lista

        first_user = data[0]
        print(first_user)
        key_sructure = ["id", "name", "username", "phone", "address", "website"]

        for i in key_sructure:
            assert i in first_user, f"campo{i}, no está en {first_user}"


#1. Caso de prueba de validar tipo de datos específicos
#for user in data [:3]:
#    assert isinstance(user["id"], int), "No es un entero"
#    assert isinstance(user["name"], str), "Name debe ser string"
#    assert "@" in user["email"], "Email debe tenre formato correcto con @" 


class TestPostUser:

    @pytest.mark.post
    def test_post_response_code(self, api_url):
        
        new_user = {
            "name": fake.name(),
            "email": fake.email(),
            "phone": fake.phone_number(),
            "createdAt": "2022-05-05"# año y tiempo q se creó el usuario
        }
        
                
        response = request.post(api_url + "user", new_user)
        assert response.status_code ==201

        data = response.json()
        print(data)
        assert "id" in data

        if "createdAt" in data:
            created_at = data["createdAt"]
            current_year = datetime.now().year
            assert str(current_year) in created_at , f"no está en el año"


class TestUserWorkflow:
    def test_completo_users(self, api_url):
        logger.info("Tests encadenados: GET, POST, PUT, PATCH, DELETE")
        logger.info("1. GET Obtener usuarios")
        #GET: obtener los usuarios
        response = request.get(api_url + "users")
        data = response.json()
        check.equal(response.status_code,200)
        check.is true(len(data) >0)  
               
        #data = validate_api_response(
        #   response= response,
        #   expected_status=200,
        #   expected_fields=[],
        #   max_time=2.0     
        #)

        print("2. POST Crear usuarios")
       
        new_user = {
            "name": fake.name(),
            "email": fake.email(),
            "phone": fake.phone_number(),
            "createdAt": "2022-05-05"# año y tiempo q se creó el usuario
        }
        
                
        response = request.post(api_url + "user", new_user)
        assert response.status_code ==201
       


