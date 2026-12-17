// Standalone fork defaults. Explicit environment settings still win.
process.env.PORT ??= '3310';
process.env.HH_TZ ??= 'Africa/Cairo';
process.env.HH_HELPER ??= 'off';
process.env.HH_TELEMETRY ??= 'off';
const { main } = await import('./app.js');
await main();
