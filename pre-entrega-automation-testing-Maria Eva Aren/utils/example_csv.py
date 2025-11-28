
#import os #se pasó a herlpers.py
#from .helpers import get_file_path
import csv
import json
from pathlib import Path

def get_login_csv(csv_file="data_login.csv"):  #para leer el archivo csv
   
   #se crea una ruta relativa
   #current_file = os.path.dirname(__file__)  #archivo en el q estoy
   #csv_file = os.path.join(current_file, "..", "data", csv_file)
    #es lo mismo q; ../data/data_login.csv
   #csv_file = os.path.abspath(csv_file)

   #csv_file = get_file_path(csv_file, "data")


    # es lo mismo q: ../data/data_login.csv
    csv_file = Path(__file__).parent.parent / "data" / csv_file
    casos = []



    with open(csv_file, newline='') as h:  #transforma mi archivo en 1 diccionario con clave-valor
        read = csv.DictReader(h)  #este sería mi diccionario
    #lo q hace es: username: "el valor", password: "el valor", login_example: "true"
    
        

        for i in read:  #recorro el diccionario, lo sepro x valores
            username = i["username"]
            password = i["password"]
            login_example = i["login_example"].lower() == "true"  #convierte a booleano
            casos.append((username, password, login_example)) #transforma los datos en tuplas y los agrega a la lista
    return casos  #retorno la lista de tupla del paso anterior


def get_login_json(json_file="data_login.json"):  #para leer el archivo json
   current_file = os.path.dirname(__file__)
   json_file = os.path.join(current_file, "..", "data", json_file)
    #es lo mismo q; ../data/data_login.json
   json_file = os.path.abspath(json_file)

   casos = []

   with open(json_file) as j:  #transforma mi archivo en 1 diccionario con clave-valor
       data = json.load(j)
       
       for i in data:
           username = i["username"]
           password = i["password"]
           login_example = i["login_example"]
           casos.append((username, password, login_example))
   return casos

