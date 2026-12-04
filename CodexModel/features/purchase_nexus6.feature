Feature: Purchase a phone from Demoblaze
  As a shopper
  I want to buy a phone from the catalog
  So that the order is confirmed with an order ID

  Scenario: Purchase a Nexus 6
    Given I open the Demoblaze store
    When I select the Nexus 6
    And I add the Nexus 6 to the cart
    And I open the cart and place the order
    And I complete the purchase with realistic customer details
    Then the purchase confirmation includes an order ID and success message
