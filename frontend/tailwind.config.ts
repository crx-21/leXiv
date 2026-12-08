import type { Config } from "tailwindcss";
import aria from "tailwindcss-react-aria-components";

export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: { extend: {} },
  plugins: [aria],
} satisfies Config;
