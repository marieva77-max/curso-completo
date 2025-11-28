#from selenium import webdriver 
#import time 
#driver = webdriver.Chrome() #O firefox(), Edge()
#driver.get("https://www.google.com") 
#print("Título:" , driver.title)
#time.sleep(5) 
#driver.quit()


from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By #LLAMAR A LOS SELECTORES
from selenium.webdriver.common.keys import Keys #PASAR DATOS
from selenium.webdriver.chrome.service import Service
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get('https://duckduckgo.com/')
time.sleep(5)

buscar = "Selenium python"
cuadro_buscar = driver.find_element(By.NAME , "q")
cuadro_buscar.send_keys(buscar)
cuadro_buscar.send_keys(Keys.RETURN) # EMULA UN ENTER

driver.save_screenshot('busquedaSelenium.png')
time.sleep(7)


primer_result =  driver.find_element(By.CLASS_NAME, 'eVNpHGjtxRBq_gLOfGDr ')
url_result= primer_result.get_attribute('href')
primer_result.click()




time.sleep(7)