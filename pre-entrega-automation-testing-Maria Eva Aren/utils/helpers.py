from selenium import webdriver
from selenium.webdriver.common.by import By
#from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
#import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os


URL = "https://www.saucedemo.com/"
#USERNAME = "standard_user"
#PASSWORD = "secret_sauce"

def get_driver():
    
    #options = Options()
    #options.add_argument("--start-maximized")


    #instalación del driver
    Service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=Service)

    #time.sleep(5)
    driver.implicitly_wait(10)  #si ejecuta el test en menos de 5 corta, no espera a los 5 segundos
    driver.implicitly_wait(15)  #sobreescribe al anterior

    return driver



def login_saucedemo(driver):
    driver.get(URL)
    
    #ingresar las credenciales
    
    WebDriverWait(driver, 10).until(   #esoera 10 segundos hasta que el elemento sea clickable
        EC.element_to_be_clickable((By.NAME, "user-name"))  #si etsá clickable el campo, sigue
    ).send_keys(USERNAME)  #resuelve poniendo el usrname
                            #y si no existe, pasan los 10 segundos, tira error
    #driver.find_element(By.NAME, "user-name").send_keys(USERNAME)  #se anula xq está el paso anterior
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)
    driver.find_element(By.ID, "login-button").click()
    
    #time.sleep(7)


def get_file_path(file_name, folder="data"):
   current_file = os.path.dirname(__file__)  #archivo en el q estoy
   file_path = os.path.join(current_file, "..", folder, file_name)
   return os.path.abspath(file_path)