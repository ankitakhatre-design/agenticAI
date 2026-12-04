import re

from behave import given, when, then

from pages.pages import CartPage, OrderPage, ProductPage, StorePage


@given("I open the Demoblaze store")
def open_store(context):
    context.store = StorePage(context.driver)
    context.store.open()


@when("I select the Nexus 6")
def select_product(context):
    context.store.select_nexus_6()
    context.product = ProductPage(context.driver)


@when("I add the Nexus 6 to the cart")
def add_product(context):
    context.product.add_to_cart()


@when("I open the cart and place the order")
def open_cart_and_order(context):
    context.cart = CartPage(context.driver)
    context.cart.open()
    context.cart.place_order()
    context.order = OrderPage(context.driver)


@when("I complete the purchase with realistic customer details")
def complete_purchase(context):
    # Fictional values for the public demo store. The card number is a test value.
    customer = {
        "name": "Alex Morgan",
        "country": "United States",
        "city": "Portland",
        "card": "4111111111111111",
        "month": "12",
        "year": "2028",
    }
    context.confirmation_title, context.confirmation_details = context.order.complete_purchase(customer)


@then("the purchase confirmation includes an order ID and success message")
def verify_confirmation(context):
    assert context.confirmation_title.lower() == "thank you for your purchase!", (
        f"Unexpected confirmation: {context.confirmation_title}"
    )
    match = re.search(r"Id:\s*(\d+)", context.confirmation_details)
    assert match, f"Confirmation did not include an order ID: {context.confirmation_details}"
    context.order_id = match.group(1)
    print(f"\nOrder ID: {context.order_id}")
    print(f"Confirmation message: {context.confirmation_title}")
