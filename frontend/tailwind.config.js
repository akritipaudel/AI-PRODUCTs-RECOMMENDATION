/** @type {import('tailwindcss').Config} */
export default {
  darkMode: "class",
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
  colors: {
    primary: "#C5A572",
  },
  fontFamily: {
    poppins: ["Poppins", "sans-serif"],
  },
},
  },
  plugins: [],
}