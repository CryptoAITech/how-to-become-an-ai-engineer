import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

export default defineConfig({
  plugins: [react()],
  build: { outDir: "site" },                       // the static files a CDN or nginx serves
  server: { port: 5173, strictPort: true },
  preview: { port: 5173, strictPort: true },
});
