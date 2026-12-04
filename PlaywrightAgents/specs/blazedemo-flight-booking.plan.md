# BlazeDemo Flight Booking E2E Plan

## Application Overview

End-to-end QA coverage for booking a flight on BlazeDemo, from selecting a route and flight through checkout and purchase confirmation. Use only synthetic passenger and sandbox payment data. Each test starts in a fresh browser context at https://blazedemo.com. Confirmation integrity is explicitly checked because the observed checkout fixture displayed itinerary and payment values that did not match the selected flight and entered details.

## Test Scenarios

### 1. Flight Booking and Purchase

**Seed:** `tests/seed.spec.ts`

#### 1.1. Book a flight and verify successful purchase confirmation

**File:** `tests/flight-booking/purchase-confirmation.spec.ts`

**Steps:**
  1. Open https://blazedemo.com in a fresh browser context.
    - expect: The BlazeDemo home page loads and shows departure and destination selectors and a Find Flights control.
  2. Choose Paris as the departure city and Buenos Aires as the destination, then submit Find Flights.
    - expect: The results page identifies the requested Paris-to-Buenos Aires route.
    - expect: A flight table is shown with flight number, airline, departure and arrival times, price, and a Choose This Flight control for each option.
  3. Select flight 9696 (Aer Lingus, listed at $200.98) from the results.
    - expect: The checkout page opens.
    - expect: The reserved itinerary shows flight 9696, Aer Lingus, Paris to Buenos Aires, and the selected fare; any fees and total are displayed consistently.
  4. Enter synthetic passenger details (Taylor Tester, 123 Main St., Portland, OR 97201), select Visa, enter sandbox card number 4111111111111111, expiration month 12 and year 2030, and cardholder name Taylor Tester. Leave Remember me unchecked.
    - expect: All entered values remain in their corresponding fields.
    - expect: No real personal or payment information is used.
  5. Submit Purchase Flight.
    - expect: The confirmation page opens and displays a purchase thank-you heading.
    - expect: A non-empty transaction ID, purchase status, amount and currency, masked card number ending in 1111, authorization code, and transaction date are displayed.
    - expect: The confirmation amount agrees with the checkout total, and the displayed payment expiration agrees with the values entered.
    - expect: The itinerary and payment details remain consistent with the chosen flight and submitted form.

#### 1.2. Reject an incomplete checkout

**File:** `tests/flight-booking/incomplete-checkout.spec.ts`

**Steps:**
  1. Open the home page in a fresh browser context, search Paris to Buenos Aires, and choose any listed flight.
    - expect: The checkout form is displayed for the selected route.
  2. Leave passenger and cardholder fields blank and submit Purchase Flight.
    - expect: The purchase is blocked.
    - expect: The page displays validation for required fields and does not navigate to a purchase confirmation or show a transaction ID.

#### 1.3. Detect itinerary and payment detail mismatches

**File:** `tests/flight-booking/confirmation-data-integrity.spec.ts`

**Steps:**
  1. In a fresh browser context, search Paris to Buenos Aires and choose flight 9696 (Aer Lingus, $200.98).
    - expect: The results identify flight 9696, Aer Lingus, and the listed fare.
  2. On checkout, compare the reserved route, airline, flight number, and price with the selected result; enter synthetic payment details with expiration 12/2030 and submit the purchase.
    - expect: Checkout itinerary values match the selected result before purchase.
    - expect: The confirmation shows a successful purchase record and its amount and expiration match checkout input.
    - expect: Fail and report a data-integrity defect if checkout or confirmation substitutes unrelated itinerary or payment values.
