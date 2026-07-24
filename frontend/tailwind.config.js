/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: {
    extend: {
      colors: {
        // Deep slate backgrounds -- never pure black, keeps depth in dark mode
        slate: {
          950: "#05060a",
          925: "#0a0d14",
          900: "#0f131c",
          850: "#151a26",
        },
        // Neon accents used sparingly -- teal for primary actions, purple for secondary/emotion states
        neon: {
          teal: "#2dd4bf",
          "teal-bright": "#5eead4",
          purple: "#a78bfa",
          "purple-bright": "#c4b5fd",
        },
      },
      fontFamily: {
        display: ["Outfit", "sans-serif"], // headings, buttons, brand
        body: ["Inter", "sans-serif"],      // paragraphs, labels, data
      },
      backdropBlur: {
        xs: "2px",
      },
      boxShadow: {
        "glow-teal": "0 0 24px rgba(45, 212, 191, 0.35)",
        "glow-purple": "0 0 24px rgba(167, 139, 250, 0.35)",
      },
    },
  },
  plugins: [],
};
