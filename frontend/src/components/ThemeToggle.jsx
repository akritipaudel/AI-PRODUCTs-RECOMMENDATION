import React, { useEffect, useState } from "react";
import { FaSun, FaMoon } from "react-icons/fa";

// ☀️🌙 Small dark/light mode toggle button
export default function ThemeToggle() {
  const [theme, setTheme] = useState(localStorage.getItem("theme") || "light");

  useEffect(() => {
    const root = window.document.documentElement;
    if (theme === "dark") root.classList.add("dark");
    else root.classList.remove("dark");
    localStorage.setItem("theme", theme);
  }, [theme]);

  return (
    <button
      onClick={() => setTheme(theme === "light" ? "dark" : "light")}
      className="p-2 rounded-full border border-gray-300 dark:border-gray-700 
                 bg-gray-100 dark:bg-gray-800 hover:scale-105 transition"
      title="Toggle theme"
    >
      {theme === "light" ? (
        <FaMoon className="text-indigo-600" />
      ) : (
        <FaSun className="text-yellow-400" />
      )}
    </button>
  );
}
