const { test, expect } = require('@playwright/test');

test('صفحه اصلی سایت باید باز شود', async ({ page }) => {

    await page.goto('http://127.0.0.1:5000');

    await expect(page.locator('body')).toContainText('Hamid Job Center');

});