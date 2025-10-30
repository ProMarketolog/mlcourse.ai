/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          50: 'hsl(210, 100%, 95%)',
          100: 'hsl(210, 100%, 90%)',
          500: 'hsl(210, 100%, 50%)',
          900: 'hsl(210, 100%, 20%)',
        },
        secondary: {
          50: 'hsl(280, 100%, 95%)',
          500: 'hsl(280, 100%, 50%)',
          900: 'hsl(280, 100%, 20%)',
        },
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
        mono: ['Fira Code', 'monospace'],
      },
    },
  },
  plugins: [],
}
