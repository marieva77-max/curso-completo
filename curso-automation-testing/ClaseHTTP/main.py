#test para API / REST

"""
API = > aplicación que permite la comunicación entre diferentes sistemas a través de protocolos HTTP
        application programming interface
        conecta el backing con el fronten
        
        Hay varios protocolos q permiten conectarse unos con otros:
        get, obtener datos
        post, crear datos, enviar datos al servidor
        put, actualizar datos, reemplazar datos o edición completa
        patch, modificar datos, edita datos parciales
        delete, eliminar datos

para crear una API REST se puede usar: pip install requests
permite ejecutar peticiones HTTP desde python

Comunicación entre cliente y servidor, backend y frontend
Códigos de estado HTTP:
100-> información correcta
200-> éxito
300-> redirección o error de comunicación
400-> error del cliente
500-> error del servidor


"""

from urllib import response
import requests

URL_API = "https://jsonplaceholder.typicode.com"

#def get_users(): #con esta fucción obtenemos los códigos de estado
#    print("obteniendo users.....")

#    response = requests.get(URL_API + "/users")

#    print(response.status_code)

#    assert response.status_code == 200

#    data = response.json()
#    print(data)

# get_users()

#def post_user():  #con esta función creamos usuarios
#    print("creando usuarios")

#    new_user = {  #en esta variable pongo los datos del nuevo usuario creando un diccionario
#        "name": "Juan Perez",
#        "username": "juanperez",
#        "email": "juanperez@example.com"
#    }

#    response = requests.post(URL_API + "/users", json=new_user)
#    print(response.status_code) #imprime el código de estado
#    data = response.json()  #convierte la respuesta en formato json
#    print(data)  #imprime los datos del nuevo usuario creado
#post_user()


#def put_user():  #con esta función actualizamos usuarios
#    print("actualizando total de usuarios")

#   user_update = {
#        "id": 1,
#        "name": "Juan Perez Actualizado",
#        "username": "juanperezactualizado",
#        "email": "juanperezactualizado@example.com"
#    }

#    response = requests.put(URL_API + "/users/1", user_update)
   
#    print(response.status_code)
    
#put_user()


#def patch_user():  #con esta función actualizamos 1 usuario en parte, edita un sólo campo
#    print("actualizando usuario")

#   user_update = {
#        "id": 1,
#        "email": "cacho@example.com"
#    }

#    response = requests.patch(URL_API + "/users/1", user_update)

#    print(response.status_code)

#patch_user()

def delete_user():  #con esta función eliminamos usuarios
    print("eliminando usuario")
    
    user_delete = {
        "id": 1,
        "email": "cacho@example.com"
    }

    response = requests.delete(URL_API + "/users/1")

    print(response.status_code)
delete_user()

