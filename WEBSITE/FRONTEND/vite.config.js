import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";
import fs from "node:fs";
import path from "node:path";
// Config tailwind CSS
import tailwindcss from "@tailwindcss/vite";

// https://vite.dev/config/
export default defineConfig({
  plugins: [react(), tailwindcss()],
  server: {
    host: "localhost",
    port: 5173,
    https: {
      key: fs.readFileSync(path.resolve(import.meta.dirname, "../certs/key.pem")),
      cert: fs.readFileSync(path.resolve(import.meta.dirname, "../certs/cert.pem")),
    },
  },
  resolve: {
    alias: {
      "@": path.resolve(import.meta.dirname, "./src"),
    },
  },
});
