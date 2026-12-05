/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./app/**/*.{js,jsx}", "./components/**/*.{js,jsx}"],
  theme: {
    extend: {
      colors: {
        ink: "#09111D",
        panel: "#111E2D",
        elevated: "#172638",
        line: "#26384B",
        teal: "#31C6B0",
        muted: "#91A2B6"
      },
      boxShadow: {
        glow: "0 0 40px rgba(49, 198, 176, 0.08)"
      }
    }
  },
  plugins: []
};
