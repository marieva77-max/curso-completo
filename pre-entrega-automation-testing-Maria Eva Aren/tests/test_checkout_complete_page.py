import pytest
from page_login_page import LoginPage
from page.inventory_page import InventoryPage
from page.cart_page import CartPage
from page.checkout_page import CheckoutPage
from page.checkout_Complete_page import CheckoutCompletePage
import time


def test_complete_purchase_flow(driver):
    login = LoginPage(driver)
    inventory = InventoryPage(driver)
    cart = CartPage(driver)
    checkout = CheckoutPage(driver)
    complete = CheckoutCompletePage(driver)

    #login
    login.open()
    login.login("standard_user", "secret_sauce")
    time.sleep (5)

    #agrega producto al carrito
    inventory.add_product_to_cart(0)
    inventory.go_to_cart()
    
    #ir al checkout
    cart.go_to_checkout()

    #llenar info
    checkout.fill_customer_info("John", "Doe", "12345")
    checkout.continue_to_overview()

   #completar compra
   driver.get("https://www.saucedemo.com/checkout-complete.html")

   #verificar página completada
   assert complete.is_at_page()
   assert "Thank you for your order!" in complete.get_success_message()
   assert complete.is_success_image_displayed()

   #volver al inicio
   complete.back_to_home()
   assert inventory.is_at_page()









def test_checkout_validation(driver)
    login = LoginPage(driver)
    inventory = InventoryPage(driver)
    cart = CartPage(driver)
    checkout = CheckoutPage(driver)

    login.open()
    login.login("standard_user", "secret_sauce")

    time.sleep(5)

    inventory.add_product_to_cart(0)
    inventory.go_to_cart()
    cart.go_to_checkout()

    #tratar d eseguir sin info
    checkout.continue_to_overview()

    error_message = checkout.get_error_message()
    assert "First name is required" in error_message
    







