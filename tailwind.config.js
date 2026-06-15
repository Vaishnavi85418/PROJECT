/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  darkMode: "class",
  theme: {
    extend: {
      colors: {
        industrial: {
          navy: "#081826",
          blue: "#0f2d4a",
          steel: "#64748b",
          orange: "#f97316",
          amber: "#f59e0b",
          smoke: "#e2e8f0"
        }
      },
      fontFamily: {
        display: ["Inter", "ui-sans-serif", "system-ui"],
        body: ["Inter", "ui-sans-serif", "system-ui"]
      },
      boxShadow: {
        glow: "0 20px 80px rgba(249, 115, 22, 0.22)",
        steel: "0 20px 70px rgba(15, 45, 74, 0.22)"
      },
      backgroundImage: {
        grid: "linear-gradient(rgba(255,255,255,.06) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,.06) 1px, transparent 1px)"
      },
      animation: {
        shine: "shine 3s linear infinite",
        float: "float 5s ease-in-out infinite",
        typing: "typing 4s steps(42, end) infinite alternate"
      },
      keyframes: {
        shine: {
          "0%": { transform: "translateX(-120%) skewX(-18deg)" },
          "100%": { transform: "translateX(220%) skewX(-18deg)" }
        },
        float: {
          "0%, 100%": { transform: "translateY(0)" },
          "50%": { transform: "translateY(-14px)" }
        },
        typing: {
          "0%": { width: "0%" },
          "45%, 100%": { width: "100%" }
        }
      }
    }
  },
  plugins: []
};
