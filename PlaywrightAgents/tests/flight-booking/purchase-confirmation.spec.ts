import { test, expect } from '@playwright/test';

test.describe('Flight Booking and Purchase', () => {
  test('Book a flight and verify successful purchase confirmation', async ({ page }) => {
    await page.goto('https://blazedemo.com');

    await page.locator('select[name="fromPort"]').selectOption('Paris');
    await page.locator('select[name="toPort"]').selectOption('Buenos Aires');
    await page.getByRole('button', { name: 'Find Flights' }).click();

    await page.locator('input[type="submit"][value="Choose This Flight"]').first().click();

    await page.getByRole('textbox', { name: 'Name', exact: true }).fill('Taylor Tester');
    await page.getByRole('textbox', { name: 'Address' }).fill('123 Main St.');
    await page.getByRole('textbox', { name: 'City' }).fill('Portland');
    await page.getByRole('textbox', { name: 'State' }).fill('OR');
    await page.getByRole('textbox', { name: 'Zip Code' }).fill('97201');
    await page.getByRole('combobox').selectOption('visa');
    await page.getByRole('textbox', { name: 'Credit Card Number' }).fill('4111111111111111');
    await page.getByRole('textbox', { name: 'Month' }).fill('12');
    await page.getByRole('textbox', { name: 'Year' }).fill('2030');
    await page.getByRole('textbox', { name: 'Name on Card' }).fill('Taylor Tester');

    await page.getByRole('button', { name: 'Purchase Flight' }).click();
    await expect(page.getByRole('heading', { name: 'Thank you for your purchase today!' })).toBeVisible();
  });
});