import { spawn } from "child_process";

// Start Django server
const django = spawn("python", ["manage.py", "runserver", "0.0.0.0:5000"], {
  stdio: "inherit",
  env: process.env,
});

django.on("error", (err) => {
  console.error("Failed to start Django server:", err);
  process.exit(1);
});

django.on("exit", (code) => {
  console.log(`Django server exited with code ${code}`);
  process.exit(code ?? 0);
});

// Handle process termination
process.on("SIGINT", () => {
  django.kill("SIGINT");
});

process.on("SIGTERM", () => {
  django.kill("SIGTERM");
});
