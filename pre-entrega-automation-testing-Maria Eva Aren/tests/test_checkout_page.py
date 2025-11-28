import pytest
from page_login_page import LoginPage
from page.inventory_page import InventoryPage
from page.cart_page import CartPage
from page.checkout_page import CheckoutPage
import time


def test_checkout_oricess(driver):
    login = LoginPage(driver)
    inventory = InventoryPage(driver)
    cart = CartPage(driver)
    checkout = CheckoutPage(driver)

    login.open()
    login.login("standard_user", "secret_sauce")
    time.sleep (5)

    #agrega producto al carrito
    inventory.add_product_to_cart(0)
    inventory.go_to_cart()
    time.sleep(5)
    cart.go_to_checkout()
    time,sleep(3)

    assert checkeout.is_at_page()

    #llenar info
    checkout.fill_customer_info("John", "Doe", "12345")
    checkout.continue_to_overview()

    assert "checkout-stpe-two" in driver.current_url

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
    
