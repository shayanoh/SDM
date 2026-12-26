import { defineConfig } from "@playwright/test";

// The UI runs against the in-memory MockBridge in a plain browser.
export default defineConfig({
  testDir: "e2e",
  // The longest grabber test needs more than the default 30s on a busy machine.
  timeout: 60_000,
  // PW_CHANNEL=chrome uses the installed Chrome instead of Playwright's browser.
  use: {
    baseURL: "http://localhost:1420",
    channel: process.env.PW_CHANNEL,
  },
  webServer: {
    command: "pnpm dev",
    port: 1420,
    reuseExistingServer: true,
  },
});
