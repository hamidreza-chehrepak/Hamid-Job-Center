const { defineConfig } = require('@playwright/test');

module.exports = defineConfig({
    testDir: './tests',

    projects: [
        {
            name: 'Chrome',
            use: {
                channel: 'chrome',
                headless: false
            }
        },
        {
            name: 'Edge',
            use: {
                channel: 'msedge',
                headless: false
            }
        }
    ]
});