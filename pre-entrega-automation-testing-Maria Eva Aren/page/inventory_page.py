from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC    



class InventoryPage:

    URL_CURRENT = "/inventory.html"
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LINK_BUTTON = (By.ID, "logout_sidebar_link")



    def __init__(self, driver):
        self.driver = driver

    def is_at_page(self):
        return self.URL_CURRENT in self.driver.current_url

    def logout(self):
        self.driver.find_element(*self.MENU_BUTTON).click()
        time.sleep(5)
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.LINK_BUTTON)
        ).click()





   # def get_inventory_items(self):
   #     return self.driver.find_elements_by_class_name("inventory_item")

   # def get_item_name(self, item_element):
   #     return item_element.find_element_by_class_name("inventory_item_name").text

   # def get_item_price(self, item_element):
   #     return item_element.find_element_by_class_name("inventory_item_price").text

   # def add_item_to_cart(self, item_element):
   #     add_button = item_element.find_element_by_class_name("btn_inventory")
   #     add_button.click()

   # def remove_item_from_cart(self, item_element):
   #     remove_button = item_element.find_element_by_class_name("btn_inventory")
   #     remove_button.click()